"""Coordinate task state changes using the published business-module contracts."""

from dataclasses import replace
from uuid import uuid4

from vazhi.modules.goal_understanding.public import GoalStatus, GoalUnderstanding
from vazhi.modules.guidance.public import (
    GuidanceAction,
    GuidanceInstruction,
    GuidanceInstructionKind,
    GuidanceRequest,
    GuidanceRequestError,
    GuidanceTemplateError,
    GuidanceVariant,
    LanguageCode,
    render_guidance,
    render_step_dictation,
)
from vazhi.modules.navigation.public import (
    NavigationAction,
    NavigationContext,
    NavigationContextError,
    NavigationDecision,
    NavigationSignal,
    decide_navigation,
)
from vazhi.modules.step_verification.public import (
    EvidenceProvenance,
    EvidenceReport,
    EvidenceReportError,
    VerificationContextError,
    VerificationResult,
    VerificationStatus,
    evaluate_evidence,
)
from vazhi.modules.task_orchestration.models import (
    ActiveTaskConflictError,
    InvalidTaskDecisionError,
    StaleTaskStateError,
    TaskCollaborationError,
    TaskControl,
    TaskInitializationError,
    TaskProgress,
    TaskResult,
    TaskSnapshot,
    TaskState,
    TaskStateError,
)
from vazhi.modules.workflow_definition.public import (
    WorkflowCatalogue,
    WorkflowDefinition,
    WorkflowNotFoundError,
    WorkflowStep,
)


class TaskOrchestrator:
    """Apply deterministic task policies; callers own session storage and commits."""

    def __init__(self, workflows: WorkflowCatalogue) -> None:
        self._workflows = workflows

    def start_task(
        self,
        goal: GoalUnderstanding,
        active_task: TaskSnapshot | None,
        language: LanguageCode,
    ) -> TaskResult:
        """Initialize the supported workflow without retaining goal parameter values."""
        if active_task is not None:
            if not isinstance(active_task.state, TaskState):
                raise TaskStateError("current session task has an invalid state")
            if active_task.state in (TaskState.ACTIVE, TaskState.PAUSED):
                raise ActiveTaskConflictError("session already has a non-terminal task")
        if (
            goal.status is not GoalStatus.MATCHED
            or goal.workflow_id is None
            or goal.missing_parameters
        ):
            raise TaskInitializationError("goal must be matched with all required parameters")

        try:
            workflow = self._workflows.get_workflow(goal.workflow_id)
        except WorkflowNotFoundError as exc:
            raise TaskInitializationError("goal does not identify a supported workflow") from exc

        parameter_names = [name for name, _ in goal.parameters]
        supplied_parameter_names = set(parameter_names)
        if len(supplied_parameter_names) != len(parameter_names):
            raise TaskInitializationError("goal contains duplicate parameters")
        if not supplied_parameter_names <= set(workflow.supported_parameters):
            raise TaskInitializationError("goal contains unsupported parameters")

        first_step = workflow.steps[0]
        request = _guidance_request(
            GuidanceInstructionKind.ACTION,
            first_step.action_id,
            first_step.expected_outcome_id,
            language,
        )
        guidance = _render(request)
        task = TaskSnapshot(
            task_id=str(uuid4()),
            workflow_id=workflow.id,
            workflow_version=workflow.workflow_version,
            state=TaskState.ACTIVE,
            current_step_id=first_step.id,
            state_version=0,
            last_guidance_request=request,
        )
        return TaskResult(task=task, guidance=guidance)

    def handle_evidence(
        self,
        task: TaskSnapshot,
        expected_state_version: int,
        evidence: EvidenceReport,
        language: LanguageCode,
    ) -> TaskResult:
        """Evaluate user-reported evidence and return a candidate task snapshot."""
        self._require_current(task, expected_state_version, TaskState.ACTIVE)
        if not isinstance(evidence, EvidenceReport):
            raise TaskCollaborationError("evidence must use the M09 public report contract")
        workflow = self._get_task_workflow(task)
        try:
            verification = evaluate_evidence(workflow, task.current_step_id, evidence)
            navigation = decide_navigation(
                NavigationContext(
                    workflow=workflow,
                    current_step_id=task.current_step_id,
                    signal=_navigation_signal(verification),
                    trigger_id=(
                        verification.matched_trigger_id
                        if verification.status is VerificationStatus.FAILED
                        else None
                    ),
                )
            )
        except (EvidenceReportError, VerificationContextError, NavigationContextError) as exc:
            raise TaskCollaborationError(
                "task collaborators rejected the supplied context"
            ) from exc

        self._validate_decision(workflow, task.current_step_id, verification, navigation)
        next_step_id = task.current_step_id
        state = task.state
        request: GuidanceRequest

        if navigation.action is NavigationAction.ADVANCE:
            assert navigation.target_step_id is not None
            next_step_id = navigation.target_step_id
            target = _step(workflow, next_step_id)
            request = _guidance_request(
                GuidanceInstructionKind.ACTION,
                target.action_id,
                target.expected_outcome_id,
                language,
            )
        elif navigation.action is NavigationAction.RECOVER:
            assert navigation.target_step_id is not None
            next_step_id = navigation.target_step_id
            target = _step(workflow, next_step_id)
            request = _guidance_request(
                GuidanceInstructionKind.RECOVERY,
                target.action_id,
                target.expected_outcome_id,
                language,
            )
        elif navigation.action is NavigationAction.CLARIFY:
            current = _step(workflow, task.current_step_id)
            request = GuidanceRequest(
                kind=GuidanceInstructionKind.CLARIFICATION,
                language=language,
                expected_response_id=current.expected_outcome_id,
            )
        else:
            state = TaskState.COMPLETED
            final_step = _step(workflow, task.current_step_id)
            request = GuidanceRequest(
                kind=GuidanceInstructionKind.COMPLETION,
                language=language,
                expected_response_id=final_step.expected_outcome_id,
            )

        guidance = _render(request)
        updated = replace(
            task,
            state=state,
            current_step_id=next_step_id,
            state_version=task.state_version + 1,
            last_guidance_request=(
                task.last_guidance_request
                if navigation.action is NavigationAction.CLARIFY
                else request
            ),
        )
        return TaskResult(
            task=updated,
            guidance=guidance,
            navigation_decision=navigation,
            verification_result=verification,
        )

    def handle_control(
        self,
        task: TaskSnapshot,
        expected_state_version: int,
        control: TaskControl,
        language: LanguageCode,
    ) -> TaskResult:
        """Apply lifecycle controls or re-render current guidance without progression."""
        self._require_current(task, expected_state_version)
        if control is TaskControl.BACK and task.state is TaskState.ACTIVE:
            workflow = self._get_task_workflow(task)
            index = workflow.steps.index(_step(workflow, task.current_step_id))
            if index == 0:
                raise TaskStateError("already at the first step")
            previous = workflow.steps[index - 1]
            request = _guidance_request(
                GuidanceInstructionKind.ACTION,
                previous.action_id,
                previous.expected_outcome_id,
                language,
            )
            guidance = _render(request)
            updated = replace(
                task,
                current_step_id=previous.id,
                state_version=task.state_version + 1,
                last_guidance_request=request,
            )
            return TaskResult(task=updated, guidance=guidance)
        if control in (TaskControl.REPEAT, TaskControl.HELP):
            if task.state is not TaskState.ACTIVE:
                raise TaskStateError("guidance controls require an active task")
            request = replace(task.last_guidance_request, language=language)
            if control is TaskControl.HELP:
                request = replace(request, variant=GuidanceVariant.SIMPLIFIED)
            return TaskResult(task=task, guidance=_render(request))

        if control is TaskControl.PAUSE and task.state is TaskState.ACTIVE:
            updated = replace(task, state=TaskState.PAUSED, state_version=task.state_version + 1)
            return TaskResult(task=updated)
        if control is TaskControl.RESUME and task.state is TaskState.PAUSED:
            request = replace(task.last_guidance_request, language=language)
            guidance = _render(request)
            updated = replace(
                task,
                state=TaskState.ACTIVE,
                state_version=task.state_version + 1,
                last_guidance_request=request,
            )
            return TaskResult(task=updated, guidance=guidance)
        if control is TaskControl.CANCEL and task.state in (TaskState.ACTIVE, TaskState.PAUSED):
            updated = replace(task, state=TaskState.CANCELLED, state_version=task.state_version + 1)
            return TaskResult(task=updated)
        raise TaskStateError("control is invalid for the task's current state")

    def progress(self, task: TaskSnapshot) -> TaskProgress:
        """Count steps in the current validated workflow order."""
        workflow = self._get_task_workflow(task)
        index = workflow.steps.index(_step(workflow, task.current_step_id))
        total = len(workflow.steps)
        return TaskProgress(
            current_step=index + 1,
            completed_steps=total if task.state is TaskState.COMPLETED else index,
            total_steps=total,
        )

    def recovery_trigger_ids(self, task: TaskSnapshot) -> tuple[str, ...]:
        """Expose the declared mistake reports for an active step."""
        if task.state is not TaskState.ACTIVE:
            return ()
        workflow = self._get_task_workflow(task)
        return tuple(
            recovery.trigger_id
            for recovery in workflow.recovery_paths
            if recovery.from_step_id == task.current_step_id
        )

    def dictation_cues(
        self, task: TaskSnapshot, language: LanguageCode
    ) -> tuple[GuidanceInstruction, ...]:
        """Project help for the current field without altering task state."""
        if task.state is not TaskState.ACTIVE:
            return ()
        return render_step_dictation(self._get_task_workflow(task), task.current_step_id, language)

    def _get_task_workflow(self, task: TaskSnapshot) -> WorkflowDefinition:
        try:
            workflow = self._workflows.get_workflow(task.workflow_id, task.workflow_version)
        except WorkflowNotFoundError as exc:
            raise TaskCollaborationError("task workflow version is unavailable") from exc
        _step(workflow, task.current_step_id)
        return workflow

    @staticmethod
    def _require_current(
        task: TaskSnapshot,
        expected_state_version: int,
        required_state: TaskState | None = None,
    ) -> None:
        if not isinstance(task.state, TaskState):
            raise TaskStateError("task has an invalid lifecycle state")
        if (
            isinstance(task.state_version, bool)
            or not isinstance(task.state_version, int)
            or task.state_version < 0
        ):
            raise TaskStateError("task has an invalid state version")
        if (
            isinstance(expected_state_version, bool)
            or not isinstance(expected_state_version, int)
            or expected_state_version < 0
        ):
            raise StaleTaskStateError("expected task state version is invalid")
        if task.state_version != expected_state_version:
            raise StaleTaskStateError("task state version is stale")
        if required_state is not None and task.state is not required_state:
            raise TaskStateError("operation is invalid for the task's current state")
        if task.state in (TaskState.COMPLETED, TaskState.CANCELLED):
            raise TaskStateError("terminal tasks cannot be changed")

    @staticmethod
    def _validate_decision(
        workflow: WorkflowDefinition,
        current_step_id: str,
        verification: VerificationResult,
        decision: NavigationDecision,
    ) -> None:
        if not isinstance(verification.status, VerificationStatus):
            raise InvalidTaskDecisionError("verification returned an invalid status")
        if verification.provenance is not EvidenceProvenance.USER_REPORTED:
            raise InvalidTaskDecisionError("only user-reported evidence is supported")
        if verification.status is VerificationStatus.FAILED and not verification.matched_trigger_id:
            raise InvalidTaskDecisionError(
                "failed evidence must identify a declared recovery trigger"
            )
        if verification.status is not VerificationStatus.FAILED and verification.matched_trigger_id:
            raise InvalidTaskDecisionError("only failed evidence may carry a recovery trigger")

        steps = workflow.steps
        step_index = next(index for index, step in enumerate(steps) if step.id == current_step_id)
        is_final = step_index == len(steps) - 1

        if decision.action is NavigationAction.CLARIFY:
            if decision.target_step_id is not None or decision.recovery_path_id is not None:
                raise InvalidTaskDecisionError("clarification must not propose a task target")
            if verification.status is VerificationStatus.SUFFICIENT:
                raise InvalidTaskDecisionError("sufficient evidence cannot produce clarification")
            return

        if decision.action is NavigationAction.ADVANCE:
            if verification.status is not VerificationStatus.SUFFICIENT or is_final:
                raise InvalidTaskDecisionError(
                    "advance requires sufficient evidence before final step"
                )
            expected_target = steps[step_index + 1].id
            if decision.target_step_id != expected_target or decision.recovery_path_id is not None:
                raise InvalidTaskDecisionError("navigation proposed an undeclared forward step")
            return

        if decision.action is NavigationAction.RECOVER:
            if (
                verification.status is not VerificationStatus.FAILED
                or not verification.matched_trigger_id
            ):
                raise InvalidTaskDecisionError("recovery requires a matched failed trigger")
            matches = [
                recovery
                for recovery in workflow.recovery_paths
                if recovery.id == decision.recovery_path_id
                and recovery.from_step_id == current_step_id
                and recovery.trigger_id == verification.matched_trigger_id
            ]
            if len(matches) != 1 or decision.target_step_id != matches[0].target_step_id:
                raise InvalidTaskDecisionError("navigation proposed an undeclared recovery route")
            return

        if decision.action is NavigationAction.NO_ACTION:
            if (
                not is_final
                or verification.status is not VerificationStatus.SUFFICIENT
                or decision.target_step_id is not None
                or decision.recovery_path_id is not None
            ):
                raise InvalidTaskDecisionError("completion requires sufficient final-step evidence")
            return

        raise InvalidTaskDecisionError("navigation returned an unsupported decision")


def _navigation_signal(result: VerificationResult) -> NavigationSignal:
    if result.status is VerificationStatus.SUFFICIENT:
        return NavigationSignal.ADVANCE_CONFIRMED
    if result.status is VerificationStatus.FAILED and result.matched_trigger_id:
        return NavigationSignal.RECOVERY_REPORTED
    return NavigationSignal.CLARIFICATION_REQUIRED


def _step(workflow: WorkflowDefinition, step_id: str) -> WorkflowStep:
    matches = [step for step in workflow.steps if step.id == step_id]
    if len(matches) != 1:
        raise TaskCollaborationError("task step is not present exactly once in its workflow")
    return matches[0]


def _guidance_request(
    kind: GuidanceInstructionKind,
    action_id: str,
    expected_response_id: str,
    language: LanguageCode,
) -> GuidanceRequest:
    try:
        action = GuidanceAction(action_id)
    except ValueError as exc:
        raise TaskCollaborationError("workflow action is not supported by guidance") from exc
    return GuidanceRequest(
        kind=kind,
        language=language,
        action_id=action,
        expected_response_id=expected_response_id,
    )


def _render(request: GuidanceRequest) -> GuidanceInstruction:
    try:
        return render_guidance(request)
    except (GuidanceRequestError, GuidanceTemplateError) as exc:
        raise TaskCollaborationError("guidance could not render the task instruction") from exc
