from dataclasses import replace
from typing import cast

import pytest

from vazhi.modules.step_verification.public import (
    EvidenceKind,
    EvidenceProvenance,
    EvidenceReport,
    EvidenceReportError,
    VerificationContextError,
    VerificationStatus,
    evaluate_evidence,
)
from vazhi.modules.workflow_definition.public import (
    RecoveryPath,
    WorkflowDefinition,
    WorkflowStep,
)


@pytest.fixture
def workflow() -> WorkflowDefinition:
    return WorkflowDefinition(
        id="maps.public_transport",
        workflow_version=1,
        supported_parameters=("destination",),
        steps=(
            WorkflowStep("search", "search_destination", "results_reported", ()),
            WorkflowStep(
                "routes",
                "choose_public_transport",
                "routes_visible_reported",
                (),
                completes_workflow=True,
            ),
        ),
        recovery_paths=(RecoveryPath("search_again", "search", "destination_missing", "search"),),
    )


def test_matching_expected_outcome_is_sufficient_and_user_reported(
    workflow: WorkflowDefinition,
) -> None:
    result = evaluate_evidence(
        workflow, "search", EvidenceReport(EvidenceKind.OUTCOME_REPORTED, "results_reported")
    )

    assert result.status is VerificationStatus.SUFFICIENT
    assert result.provenance is EvidenceProvenance.USER_REPORTED
    assert result.matched_trigger_id is None


@pytest.mark.parametrize("outcome_id", ["routes_visible_reported", "unknown_outcome"])
def test_mismatched_or_unknown_outcome_is_insufficient(
    workflow: WorkflowDefinition, outcome_id: str
) -> None:
    result = evaluate_evidence(
        workflow, "search", EvidenceReport(EvidenceKind.OUTCOME_REPORTED, outcome_id)
    )

    assert result.status is VerificationStatus.INSUFFICIENT
    assert result.provenance is EvidenceProvenance.USER_REPORTED


def test_uncertain_report_is_uncertain(workflow: WorkflowDefinition) -> None:
    result = evaluate_evidence(workflow, "search", EvidenceReport(EvidenceKind.UNCERTAIN))

    assert result.status is VerificationStatus.UNCERTAIN
    assert result.provenance is EvidenceProvenance.USER_REPORTED


def test_declared_current_step_trigger_is_failed_evidence(workflow: WorkflowDefinition) -> None:
    result = evaluate_evidence(
        workflow,
        "search",
        EvidenceReport(EvidenceKind.RECOVERY_TRIGGER_REPORTED, "destination_missing"),
    )

    assert result.status is VerificationStatus.FAILED
    assert result.provenance is EvidenceProvenance.USER_REPORTED
    assert result.matched_trigger_id == "destination_missing"


@pytest.mark.parametrize("trigger_id", ["unknown_trigger", "destination_missing"])
def test_unknown_or_wrong_step_trigger_is_insufficient(
    workflow: WorkflowDefinition, trigger_id: str
) -> None:
    result = evaluate_evidence(
        workflow,
        "routes",
        EvidenceReport(EvidenceKind.RECOVERY_TRIGGER_REPORTED, trigger_id),
    )

    assert result.status is VerificationStatus.INSUFFICIENT
    assert result.matched_trigger_id is None


def test_final_expected_outcome_is_evaluated_without_authorizing_completion(
    workflow: WorkflowDefinition,
) -> None:
    result = evaluate_evidence(
        workflow,
        "routes",
        EvidenceReport(EvidenceKind.OUTCOME_REPORTED, "routes_visible_reported"),
    )

    assert result.status is VerificationStatus.SUFFICIENT
    assert result.provenance is EvidenceProvenance.USER_REPORTED


@pytest.mark.parametrize(
    "report",
    [
        EvidenceReport(EvidenceKind.OUTCOME_REPORTED),
        EvidenceReport(EvidenceKind.RECOVERY_TRIGGER_REPORTED),
        EvidenceReport(EvidenceKind.UNCERTAIN, "results_reported"),
    ],
)
def test_invalid_report_shape_is_rejected(
    workflow: WorkflowDefinition, report: EvidenceReport
) -> None:
    with pytest.raises(EvidenceReportError):
        evaluate_evidence(workflow, "search", report)


def test_unknown_current_step_is_rejected(workflow: WorkflowDefinition) -> None:
    with pytest.raises(VerificationContextError, match="current step"):
        evaluate_evidence(
            workflow, "missing", EvidenceReport(EvidenceKind.OUTCOME_REPORTED, "results_reported")
        )


def test_non_enum_evidence_kind_is_rejected(workflow: WorkflowDefinition) -> None:
    report = EvidenceReport(cast(EvidenceKind, "outcome_reported"), "results_reported")

    with pytest.raises(EvidenceReportError, match="kind"):
        evaluate_evidence(workflow, "search", report)


def test_ambiguous_current_step_is_rejected(workflow: WorkflowDefinition) -> None:
    duplicate_step = replace(workflow.steps[0], expected_outcome_id="duplicate_outcome")
    invalid_workflow = replace(
        workflow, steps=(workflow.steps[0], duplicate_step, *workflow.steps[1:])
    )

    with pytest.raises(VerificationContextError, match="exactly one workflow step"):
        evaluate_evidence(
            invalid_workflow,
            "search",
            EvidenceReport(EvidenceKind.OUTCOME_REPORTED, "results_reported"),
        )


def test_ambiguous_recovery_trigger_is_rejected(workflow: WorkflowDefinition) -> None:
    duplicate_trigger = RecoveryPath(
        "another_search_again", "search", "destination_missing", "routes"
    )
    invalid_workflow = replace(
        workflow,
        recovery_paths=(*workflow.recovery_paths, duplicate_trigger),
    )

    with pytest.raises(VerificationContextError, match="recovery trigger is ambiguous"):
        evaluate_evidence(
            invalid_workflow,
            "search",
            EvidenceReport(EvidenceKind.RECOVERY_TRIGGER_REPORTED, "destination_missing"),
        )
