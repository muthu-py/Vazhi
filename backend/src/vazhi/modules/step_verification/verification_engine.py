"""Pure evaluation of structured user-reported evidence."""

from vazhi.modules.step_verification.models import (
    EvidenceKind,
    EvidenceProvenance,
    EvidenceReport,
    EvidenceReportError,
    VerificationContextError,
    VerificationResult,
    VerificationStatus,
)
from vazhi.modules.workflow_definition.public import WorkflowDefinition


def evaluate_evidence(
    workflow: WorkflowDefinition, step_id: str, report: EvidenceReport
) -> VerificationResult:
    """Evaluate a canonical user report against one workflow step."""
    if not isinstance(report.kind, EvidenceKind):
        raise EvidenceReportError("kind must be an EvidenceKind")

    step_matches = [step for step in workflow.steps if step.id == step_id]
    if len(step_matches) != 1:
        raise VerificationContextError("current step must identify exactly one workflow step")

    if report.kind is EvidenceKind.UNCERTAIN:
        if report.identifier is not None:
            raise EvidenceReportError("uncertain reports must not include an identifier")
        return VerificationResult(VerificationStatus.UNCERTAIN, EvidenceProvenance.USER_REPORTED)

    if not isinstance(report.identifier, str) or not report.identifier:
        raise EvidenceReportError("reported outcome or trigger requires an identifier")

    step = step_matches[0]
    if report.kind is EvidenceKind.OUTCOME_REPORTED:
        status = (
            VerificationStatus.SUFFICIENT
            if report.identifier == step.expected_outcome_id
            else VerificationStatus.INSUFFICIENT
        )
        return VerificationResult(status, EvidenceProvenance.USER_REPORTED)

    matching_triggers = [
        recovery.trigger_id
        for recovery in workflow.recovery_paths
        if recovery.from_step_id == step_id and recovery.trigger_id == report.identifier
    ]
    if len(matching_triggers) > 1:
        raise VerificationContextError("recovery trigger is ambiguous for the current step")
    if matching_triggers:
        return VerificationResult(
            VerificationStatus.FAILED,
            EvidenceProvenance.USER_REPORTED,
            matched_trigger_id=matching_triggers[0],
        )
    return VerificationResult(VerificationStatus.INSUFFICIENT, EvidenceProvenance.USER_REPORTED)
