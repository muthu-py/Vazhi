import json
from copy import deepcopy
from typing import Any

import pytest

from vazhi.modules.workflow_definition.catalogue import parse_workflow_catalogue
from vazhi.modules.workflow_definition.public import (
    WorkflowDefinitionError,
    WorkflowNotFoundError,
    load_workflow_catalogue,
)


def workflow_definition(
    workflow_id: str = "maps.public_transport", version: int = 1
) -> dict[str, Any]:
    return {
        "id": workflow_id,
        "workflow_version": version,
        "supported_parameters": ["destination"],
        "steps": [
            {
                "id": "search_destination",
                "action_id": "search_destination",
                "expected_outcome_id": "destination_results_reported",
                "milestones": [],
            },
            {
                "id": "choose_transit",
                "action_id": "choose_public_transport",
                "expected_outcome_id": "routes_visible_reported",
                "milestones": ["routes_displayed"],
                "completes_workflow": True,
            },
        ],
        "recovery_paths": [
            {
                "id": "search_again",
                "from_step_id": "search_destination",
                "trigger_id": "destination_not_found_reported",
                "target_step_id": "search_destination",
            }
        ],
    }


def catalogue_text(*workflows: dict[str, Any]) -> str:
    return json.dumps({"workflows": list(workflows)})


def test_loads_shipped_workflows_and_exposes_supported_goal_metadata() -> None:
    catalogue = load_workflow_catalogue()

    summaries = catalogue.list_supported_workflows()
    assert [summary.workflow_id for summary in summaries] == [
        "gmail.send_email",
        "maps.public_transport",
    ]
    assert summaries[1].supported_parameters == ("destination",)
    assert catalogue.get_workflow("maps.public_transport").steps[0].id == "open_maps"


def test_accepts_an_additional_workflow_without_loader_changes() -> None:
    workflow = workflow_definition(workflow_id="calendar.create_event")
    workflow["steps"][0]["action_id"] = "open_calendar"
    workflow["steps"][0]["expected_outcome_id"] = "calendar_open_reported"
    catalogue = parse_workflow_catalogue(catalogue_text(workflow))

    assert catalogue.get_workflow("calendar.create_event").steps[0].action_id == "open_calendar"
    assert catalogue.list_supported_workflows()[0].workflow_id == "calendar.create_event"


def test_validation_error_identifies_workflow_and_field() -> None:
    workflow = workflow_definition(workflow_id="calendar.create_event")
    workflow["steps"][0]["action_id"] = "invalid action"

    with pytest.raises(
        WorkflowDefinitionError,
        match=r"calendar\.create_event.*steps\[0\]\.action_id",
    ):
        parse_workflow_catalogue(catalogue_text(workflow))


def test_returns_latest_version_by_default_and_exact_requested_version() -> None:
    catalogue = parse_workflow_catalogue(
        catalogue_text(workflow_definition(version=1), workflow_definition(version=2))
    )

    assert catalogue.get_workflow("maps.public_transport").workflow_version == 2
    assert catalogue.get_workflow("maps.public_transport", version=1).workflow_version == 1


def test_unknown_workflow_or_version_raises_not_found() -> None:
    catalogue = parse_workflow_catalogue(catalogue_text(workflow_definition()))

    with pytest.raises(WorkflowNotFoundError):
        catalogue.get_workflow("missing.workflow")
    with pytest.raises(WorkflowNotFoundError):
        catalogue.get_workflow("maps.public_transport", version=2)


def test_rejects_invalid_json() -> None:
    with pytest.raises(WorkflowDefinitionError, match="invalid JSON"):
        parse_workflow_catalogue("{")


def test_rejects_missing_required_field() -> None:
    data = workflow_definition()
    del data["supported_parameters"]

    with pytest.raises(
        WorkflowDefinitionError,
        match=r"maps\.public_transport.*missing required fields: supported_parameters",
    ):
        parse_workflow_catalogue(catalogue_text(data))


def test_rejects_multiple_or_non_final_completion_steps() -> None:
    data = workflow_definition()
    data["steps"][0]["completes_workflow"] = True
    with pytest.raises(WorkflowDefinitionError, match="exactly one final completion step"):
        parse_workflow_catalogue(catalogue_text(data))

    data = workflow_definition()
    data["steps"][0]["completes_workflow"] = True
    data["steps"][1]["completes_workflow"] = False
    with pytest.raises(WorkflowDefinitionError, match="exactly one final completion step"):
        parse_workflow_catalogue(catalogue_text(data))


@pytest.mark.parametrize(
    ("mutate", "message"),
    [
        (lambda data: data["workflows"][0].update(steps=[]), "at least one step"),
        (
            lambda data: data["workflows"][0]["steps"][1].update(completes_workflow=False),
            "exactly one final completion step",
        ),
        (
            lambda data: data["workflows"][0]["recovery_paths"][0].update(target_step_id="missing"),
            "unknown step",
        ),
        (
            lambda data: data["workflows"][0]["steps"][0].update(action_id="not a valid id"),
            "valid identifier",
        ),
        (
            lambda data: data["workflows"][0].update(
                supported_parameters=["destination", "destination"]
            ),
            "duplicate supported parameter",
        ),
        (
            lambda data: data["workflows"][0]["steps"][1].update(
                milestones=["routes_displayed", "routes_displayed"]
            ),
            "duplicate milestone",
        ),
    ],
)
def test_rejects_invalid_workflow_invariants(mutate: Any, message: str) -> None:
    data = {"workflows": [workflow_definition()]}
    mutate(data)

    with pytest.raises(WorkflowDefinitionError, match=message):
        parse_workflow_catalogue(json.dumps(data))


def test_rejects_duplicate_step_and_recovery_ids() -> None:
    data = workflow_definition()
    data["steps"][1]["id"] = "search_destination"
    with pytest.raises(WorkflowDefinitionError, match="duplicate step id"):
        parse_workflow_catalogue(catalogue_text(data))

    data = workflow_definition()
    data["recovery_paths"].append(deepcopy(data["recovery_paths"][0]))
    with pytest.raises(WorkflowDefinitionError, match="duplicate recovery path id"):
        parse_workflow_catalogue(catalogue_text(data))


def test_rejects_unknown_recovery_source_and_ambiguous_trigger() -> None:
    data = workflow_definition()
    data["recovery_paths"][0]["from_step_id"] = "missing"
    with pytest.raises(WorkflowDefinitionError, match="from_step_id references an unknown step"):
        parse_workflow_catalogue(catalogue_text(data))

    data = workflow_definition()
    data["recovery_paths"].append(
        {
            "id": "another_retry",
            "from_step_id": "search_destination",
            "trigger_id": "destination_not_found_reported",
            "target_step_id": "choose_transit",
        }
    )
    with pytest.raises(WorkflowDefinitionError, match="duplicate source/trigger"):
        parse_workflow_catalogue(catalogue_text(data))


def test_rejects_duplicate_workflow_version_pair() -> None:
    with pytest.raises(WorkflowDefinitionError, match="duplicate workflow version"):
        parse_workflow_catalogue(catalogue_text(workflow_definition(), workflow_definition()))


def test_recovery_loops_are_valid_and_models_are_immutable() -> None:
    catalogue = parse_workflow_catalogue(catalogue_text(workflow_definition()))
    workflow = catalogue.get_workflow("maps.public_transport")

    assert workflow.recovery_paths[0].target_step_id == "search_destination"
    with pytest.raises((AttributeError, TypeError)):
        workflow.steps[0].id = "changed"  # type: ignore[misc]
