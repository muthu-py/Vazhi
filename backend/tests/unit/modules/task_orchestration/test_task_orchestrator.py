from dataclasses import replace
from typing import cast

import pytest

from vazhi.modules.goal_understanding.public import GoalStatus, GoalUnderstanding
from vazhi.modules.guidance.public import GuidanceInstructionKind, GuidanceVariant
from vazhi.modules.navigation.public import NavigationAction, NavigationDecision
from vazhi.modules.step_verification.public import (
    EvidenceKind,
    EvidenceProvenance,
    EvidenceReport,
    VerificationResult,
    VerificationStatus,
)
from vazhi.modules.task_orchestration import task_orchestrator as module
from vazhi.modules.task_orchestration.public import (
    ActiveTaskConflictError,
    InvalidTaskDecisionError,
    StaleTaskStateError,
    TaskCollaborationError,
    TaskControl,
    TaskInitializationError,
    TaskOrchestrator,
    TaskState,
    TaskStateError,
)
from vazhi.modules.user_preferences.public import LanguageCode
from vazhi.modules.workflow_definition.public import load_workflow_catalogue


@pytest.fixture
def orchestrator() -> TaskOrchestrator:
    return TaskOrchestrator(load_workflow_catalogue())


def maps_goal(
    status: GoalStatus = GoalStatus.MATCHED,
    parameters: tuple[tuple[str, str], ...] = (("destination", "private-destination"),),
    missing_parameters: tuple[str, ...] = (),
) -> GoalUnderstanding:
    return GoalUnderstanding(
        status=status,
        workflow_id="maps.public_transport",
        parameters=parameters,
        missing_parameters=missing_parameters,
    )


def start_maps(orchestrator: TaskOrchestrator):
    return orchestrator.start_task(maps_goal(), None, LanguageCode.EN_IN)


def report_outcome(outcome_id: str) -> EvidenceReport:
    return EvidenceReport(EvidenceKind.OUTCOME_REPORTED, outcome_id)


def test_back_returns_to_previous_step_and_requires_new_evidence(
    orchestrator: TaskOrchestrator,
) -> None:
    first = start_maps(orchestrator).task
    second = orchestrator.handle_evidence(
        first, 0, report_outcome("maps_open_reported"), LanguageCode.EN_IN
    ).task
    back = orchestrator.handle_control(second, 1, TaskControl.BACK, LanguageCode.EN_IN)
    assert back.task.current_step_id == first.current_step_id
    assert back.task.state_version == 2
    assert orchestrator.progress(back.task).completed_steps == 0
    assert back.guidance is not None
    assert back.guidance.expected_response_id == "maps_open_reported"
    with pytest.raises(StaleTaskStateError):
        orchestrator.handle_control(back.task, 1, TaskControl.BACK, LanguageCode.EN_IN)
    with pytest.raises(TaskStateError):
        orchestrator.handle_control(back.task, 2, TaskControl.BACK, LanguageCode.EN_IN)
    again = orchestrator.handle_evidence(
        back.task, 2, report_outcome("maps_open_reported"), LanguageCode.EN_IN
    )
    assert again.task.current_step_id == second.current_step_id


def test_back_is_rejected_for_paused_and_terminal_tasks(orchestrator: TaskOrchestrator) -> None:
    task = start_maps(orchestrator).task
    for state in (TaskState.PAUSED, TaskState.COMPLETED, TaskState.CANCELLED):
        with pytest.raises(TaskStateError):
            orchestrator.handle_control(
                replace(task, state=state), 0, TaskControl.BACK, LanguageCode.EN_IN
            )


def test_start_pins_supported_workflow_and_returns_its_first_instruction(
    orchestrator: TaskOrchestrator,
) -> None:
    result = start_maps(orchestrator)

    assert result.task.workflow_id == "maps.public_transport"
    assert result.task.workflow_version == 1
    assert result.task.current_step_id == "open_maps"
    assert result.task.state is TaskState.ACTIVE
    assert result.task.state_version == 0
    assert result.guidance is not None
    assert result.guidance.text.strip()
    assert result.guidance.expected_response_id == "maps_open_reported"
    assert "private-destination" not in repr(result.task)


@pytest.mark.parametrize(
    ("goal", "message"),
    [
        (maps_goal(GoalStatus.UNSUPPORTED), "matched"),
        (maps_goal(missing_parameters=("destination",)), "matched"),
        (GoalUnderstanding(GoalStatus.MATCHED, "missing.workflow"), "supported workflow"),
        (maps_goal(parameters=(("unsupported", "value"),)), "unsupported parameters"),
        (
            maps_goal(parameters=(("destination", "one"), ("destination", "two"))),
            "duplicate parameters",
        ),
    ],
)
def test_start_rejects_invalid_goal_or_parameters(
    orchestrator: TaskOrchestrator, goal: GoalUnderstanding, message: str
) -> None:
    with pytest.raises(TaskInitializationError, match=message):
        orchestrator.start_task(goal, None, LanguageCode.EN_IN)


def test_start_rejects_invalid_existing_task_state(orchestrator: TaskOrchestrator) -> None:
    invalid_task = replace(start_maps(orchestrator).task, state=cast(TaskState, "invalid"))

    with pytest.raises(TaskStateError, match="invalid state"):
        orchestrator.start_task(maps_goal(), invalid_task, LanguageCode.EN_IN)


@pytest.mark.parametrize("state", [TaskState.ACTIVE, TaskState.PAUSED])
def test_start_rejects_existing_nonterminal_task(
    orchestrator: TaskOrchestrator, state: TaskState
) -> None:
    existing = replace(start_maps(orchestrator).task, state=state)

    with pytest.raises(ActiveTaskConflictError):
        orchestrator.start_task(maps_goal(), existing, LanguageCode.EN_IN)


@pytest.mark.parametrize("state", [TaskState.COMPLETED, TaskState.CANCELLED])
def test_start_allows_a_new_task_after_terminal_task(
    orchestrator: TaskOrchestrator, state: TaskState
) -> None:
    terminal = replace(start_maps(orchestrator).task, state=state)

    result = orchestrator.start_task(maps_goal(), terminal, LanguageCode.EN_IN)

    assert result.task.task_id != terminal.task_id
    assert result.task.state is TaskState.ACTIVE


def test_sufficient_evidence_advances_only_to_next_workflow_step(
    orchestrator: TaskOrchestrator,
) -> None:
    task = start_maps(orchestrator).task

    result = orchestrator.handle_evidence(
        task, 0, report_outcome("maps_open_reported"), LanguageCode.EN_IN
    )

    assert result.task.current_step_id == "search_destination"
    assert result.task.state_version == 1
    assert result.task.state is TaskState.ACTIVE
    assert result.navigation_decision is not None
    assert result.navigation_decision.action is NavigationAction.ADVANCE
    assert result.guidance is not None
    assert result.guidance.expected_response_id == "destination_results_reported"
    assert task.current_step_id == "open_maps"
    assert task.state_version == 0


@pytest.mark.parametrize(
    "report",
    [
        report_outcome("not-the-current-outcome"),
        EvidenceReport(EvidenceKind.UNCERTAIN),
    ],
)
def test_insufficient_or_uncertain_evidence_preserves_step_and_requests_clarification(
    orchestrator: TaskOrchestrator, report: EvidenceReport
) -> None:
    task = start_maps(orchestrator).task

    result = orchestrator.handle_evidence(task, 0, report, LanguageCode.EN_IN)

    assert result.task.current_step_id == task.current_step_id
    assert result.task.state_version == 1
    assert result.navigation_decision is not None
    assert result.navigation_decision.action is NavigationAction.CLARIFY
    assert result.guidance is not None
    assert "private-destination" not in repr(result.task)


def test_declared_recovery_trigger_uses_only_its_workflow_target(
    orchestrator: TaskOrchestrator,
) -> None:
    task = replace(start_maps(orchestrator).task, current_step_id="search_destination")

    result = orchestrator.handle_evidence(
        task,
        0,
        EvidenceReport(EvidenceKind.RECOVERY_TRIGGER_REPORTED, "destination_not_found_reported"),
        LanguageCode.EN_IN,
    )

    assert result.task.current_step_id == "search_destination"
    assert result.navigation_decision is not None
    assert result.navigation_decision.action is NavigationAction.RECOVER
    assert result.navigation_decision.recovery_path_id == "search_again"
    assert result.guidance is not None


def test_unknown_recovery_trigger_does_not_advance(orchestrator: TaskOrchestrator) -> None:
    task = replace(start_maps(orchestrator).task, current_step_id="search_destination")

    result = orchestrator.handle_evidence(
        task,
        0,
        EvidenceReport(EvidenceKind.RECOVERY_TRIGGER_REPORTED, "unknown_trigger"),
        LanguageCode.EN_IN,
    )

    assert result.task.current_step_id == "search_destination"
    assert result.navigation_decision is not None
    assert result.navigation_decision.action is NavigationAction.CLARIFY


def test_final_reported_outcome_completes_with_user_report_guidance(
    orchestrator: TaskOrchestrator,
) -> None:
    task = replace(start_maps(orchestrator).task, current_step_id="choose_public_transport")

    result = orchestrator.handle_evidence(
        task,
        0,
        report_outcome("route_options_visible_reported"),
        LanguageCode.EN_IN,
    )

    assert result.task.state is TaskState.COMPLETED
    assert result.task.current_step_id == "choose_public_transport"
    assert result.task.state_version == 1
    assert result.guidance is not None
    assert "reported" in result.guidance.text.lower()


def test_nonfinal_task_cannot_complete_when_navigation_proposes_no_action(
    orchestrator: TaskOrchestrator, monkeypatch: pytest.MonkeyPatch
) -> None:
    task = start_maps(orchestrator).task
    monkeypatch.setattr(
        module,
        "decide_navigation",
        lambda context: NavigationDecision(NavigationAction.NO_ACTION),
    )

    with pytest.raises(InvalidTaskDecisionError, match="completion"):
        orchestrator.handle_evidence(
            task, 0, report_outcome("maps_open_reported"), LanguageCode.EN_IN
        )


def test_out_of_workflow_navigation_target_is_rejected(
    orchestrator: TaskOrchestrator, monkeypatch: pytest.MonkeyPatch
) -> None:
    task = start_maps(orchestrator).task
    monkeypatch.setattr(
        module,
        "decide_navigation",
        lambda context: NavigationDecision(
            NavigationAction.ADVANCE, target_step_id="choose_public_transport"
        ),
    )

    with pytest.raises(InvalidTaskDecisionError, match="forward step"):
        orchestrator.handle_evidence(
            task, 0, report_outcome("maps_open_reported"), LanguageCode.EN_IN
        )


def test_malformed_evidence_is_wrapped_and_original_task_remains_unchanged(
    orchestrator: TaskOrchestrator,
) -> None:
    task = start_maps(orchestrator).task

    with pytest.raises(TaskCollaborationError):
        orchestrator.handle_evidence(
            task,
            0,
            cast(EvidenceReport, object()),
            LanguageCode.EN_IN,
        )

    assert task.current_step_id == "open_maps"
    assert task.state_version == 0


def test_malformed_m09_report_is_wrapped(orchestrator: TaskOrchestrator) -> None:
    task = start_maps(orchestrator).task
    malformed = EvidenceReport(cast(EvidenceKind, "unknown"), "maps_open_reported")

    with pytest.raises(TaskCollaborationError, match="rejected"):
        orchestrator.handle_evidence(task, 0, malformed, LanguageCode.EN_IN)


def test_stale_state_version_is_rejected(orchestrator: TaskOrchestrator) -> None:
    task = start_maps(orchestrator).task

    with pytest.raises(StaleTaskStateError):
        orchestrator.handle_evidence(
            task, 1, report_outcome("maps_open_reported"), LanguageCode.EN_IN
        )

    with pytest.raises(StaleTaskStateError, match="invalid"):
        orchestrator.handle_control(task, True, TaskControl.PAUSE, LanguageCode.EN_IN)

    invalid_task = replace(task, state_version=True)
    with pytest.raises(TaskStateError, match="invalid state version"):
        orchestrator.handle_control(invalid_task, True, TaskControl.PAUSE, LanguageCode.EN_IN)


def test_pause_resume_cancel_and_state_guards(orchestrator: TaskOrchestrator) -> None:
    task = start_maps(orchestrator).task
    paused = orchestrator.handle_control(task, 0, TaskControl.PAUSE, LanguageCode.EN_IN).task
    assert paused.state is TaskState.PAUSED
    assert paused.state_version == 1

    resumed = orchestrator.handle_control(paused, 1, TaskControl.RESUME, LanguageCode.TA_IN)
    assert resumed.task.state is TaskState.ACTIVE
    assert resumed.task.state_version == 2
    assert resumed.guidance is not None
    assert resumed.guidance.language is LanguageCode.TA_IN

    cancelled = orchestrator.handle_control(
        resumed.task, 2, TaskControl.CANCEL, LanguageCode.TA_IN
    ).task
    assert cancelled.state is TaskState.CANCELLED
    assert cancelled.state_version == 3
    with pytest.raises(TaskStateError, match="terminal"):
        orchestrator.handle_control(cancelled, 3, TaskControl.RESUME, LanguageCode.TA_IN)


def test_repeat_and_help_render_without_mutating_task(orchestrator: TaskOrchestrator) -> None:
    task = start_maps(orchestrator).task
    repeated = orchestrator.handle_control(task, 0, TaskControl.REPEAT, LanguageCode.TA_IN)
    simplified = orchestrator.handle_control(task, 0, TaskControl.HELP, LanguageCode.TA_IN)

    assert repeated.task == task
    assert repeated.guidance is not None
    assert repeated.guidance.language is LanguageCode.TA_IN
    assert simplified.task == task
    assert simplified.guidance is not None
    assert simplified.guidance.language is LanguageCode.TA_IN
    assert simplified.guidance.text
    assert task.last_guidance_request.variant is GuidanceVariant.STANDARD
    assert task.last_guidance_request.kind is GuidanceInstructionKind.ACTION


def test_paused_task_rejects_evidence_and_repeat(orchestrator: TaskOrchestrator) -> None:
    task = start_maps(orchestrator).task
    paused = orchestrator.handle_control(task, 0, TaskControl.PAUSE, LanguageCode.EN_IN).task

    with pytest.raises(TaskStateError):
        orchestrator.handle_evidence(
            paused, 1, report_outcome("maps_open_reported"), LanguageCode.EN_IN
        )
    with pytest.raises(TaskStateError):
        orchestrator.handle_control(paused, 1, TaskControl.REPEAT, LanguageCode.EN_IN)


def test_invalid_task_workflow_context_is_rejected(orchestrator: TaskOrchestrator) -> None:
    task = replace(start_maps(orchestrator).task, current_step_id="unknown_step")

    with pytest.raises(TaskCollaborationError, match="step"):
        orchestrator.handle_evidence(
            task, 0, report_outcome("maps_open_reported"), LanguageCode.EN_IN
        )

    unavailable_version = replace(task, workflow_version=99)
    with pytest.raises(TaskCollaborationError, match="version"):
        orchestrator.handle_evidence(
            unavailable_version, 0, report_outcome("maps_open_reported"), LanguageCode.EN_IN
        )


def test_m07_advance_without_a_target_is_rejected(
    orchestrator: TaskOrchestrator, monkeypatch: pytest.MonkeyPatch
) -> None:
    task = start_maps(orchestrator).task
    monkeypatch.setattr(
        module,
        "decide_navigation",
        lambda context: NavigationDecision(NavigationAction.ADVANCE),
    )

    with pytest.raises(InvalidTaskDecisionError, match="forward step"):
        orchestrator.handle_evidence(
            task, 0, report_outcome("maps_open_reported"), LanguageCode.EN_IN
        )


def test_m07_recovery_to_an_undeclared_target_is_rejected(
    orchestrator: TaskOrchestrator, monkeypatch: pytest.MonkeyPatch
) -> None:
    task = replace(start_maps(orchestrator).task, current_step_id="search_destination")
    monkeypatch.setattr(
        module,
        "decide_navigation",
        lambda context: NavigationDecision(
            NavigationAction.RECOVER,
            target_step_id="choose_public_transport",
            recovery_path_id="search_again",
        ),
    )

    with pytest.raises(InvalidTaskDecisionError, match="recovery route"):
        orchestrator.handle_evidence(
            task,
            0,
            EvidenceReport(
                EvidenceKind.RECOVERY_TRIGGER_REPORTED, "destination_not_found_reported"
            ),
            LanguageCode.EN_IN,
        )


def test_inconsistent_m09_result_is_rejected(
    orchestrator: TaskOrchestrator, monkeypatch: pytest.MonkeyPatch
) -> None:
    task = start_maps(orchestrator).task
    monkeypatch.setattr(
        module,
        "evaluate_evidence",
        lambda *args: VerificationResult(
            VerificationStatus.FAILED,
            EvidenceProvenance.USER_REPORTED,
        ),
    )

    with pytest.raises(InvalidTaskDecisionError, match="identify a declared recovery"):
        orchestrator.handle_evidence(
            task, 0, report_outcome("maps_open_reported"), LanguageCode.EN_IN
        )


def test_guidance_failure_does_not_mutate_original_task(
    orchestrator: TaskOrchestrator, monkeypatch: pytest.MonkeyPatch
) -> None:
    from vazhi.modules.guidance.public import GuidanceTemplateError

    task = start_maps(orchestrator).task

    def fail_render(request):
        raise GuidanceTemplateError("test failure")

    monkeypatch.setattr(module, "render_guidance", fail_render)
    with pytest.raises(TaskCollaborationError, match="could not render"):
        orchestrator.handle_evidence(
            task, 0, report_outcome("maps_open_reported"), LanguageCode.EN_IN
        )

    assert task.current_step_id == "open_maps"
    assert task.state_version == 0
