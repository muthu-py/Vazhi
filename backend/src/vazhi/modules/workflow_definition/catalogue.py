"""Load and validate the immutable packaged workflow catalogue."""

import json
import re
from collections.abc import Mapping
from dataclasses import dataclass
from importlib.resources import files

from vazhi.modules.workflow_definition.models import (
    RecoveryPath,
    WorkflowDefinition,
    WorkflowDefinitionError,
    WorkflowNotFoundError,
    WorkflowStep,
    WorkflowSummary,
)

_IDENTIFIER = re.compile(r"[a-z][a-z0-9_.-]*\Z")


@dataclass(frozen=True, slots=True)
class WorkflowCatalogue:
    _workflows: tuple[WorkflowDefinition, ...]

    def list_supported_workflows(self) -> tuple[WorkflowSummary, ...]:
        latest: dict[str, WorkflowDefinition] = {}
        for workflow in self._workflows:
            current = latest.get(workflow.id)
            if current is None or workflow.workflow_version > current.workflow_version:
                latest[workflow.id] = workflow

        return tuple(
            WorkflowSummary(
                workflow_id=workflow.id,
                workflow_version=workflow.workflow_version,
                supported_parameters=workflow.supported_parameters,
            )
            for workflow in sorted(latest.values(), key=lambda item: item.id)
        )

    def get_workflow(self, workflow_id: str, version: int | None = None) -> WorkflowDefinition:
        matching = [workflow for workflow in self._workflows if workflow.id == workflow_id]
        if version is None and matching:
            return max(matching, key=lambda item: item.workflow_version)

        for workflow in matching:
            if workflow.workflow_version == version:
                return workflow

        raise WorkflowNotFoundError(
            f"Workflow {workflow_id!r} version {version!r} is not available"
        )


def load_workflow_catalogue() -> WorkflowCatalogue:
    """Load packaged JSON and return a fully validated immutable catalogue."""
    try:
        contents = (
            files("vazhi.modules.workflow_definition")
            .joinpath("workflows.json")
            .read_text(encoding="utf-8")
        )
    except (ModuleNotFoundError, OSError) as exc:
        raise WorkflowDefinitionError("Unable to read packaged workflows.json") from exc
    return parse_workflow_catalogue(contents)


def parse_workflow_catalogue(contents: str) -> WorkflowCatalogue:
    """Parse JSON text and validate every workflow before exposing any of it."""
    try:
        data: object = json.loads(contents)
    except json.JSONDecodeError as exc:
        raise WorkflowDefinitionError(
            f"workflows.json:{exc.lineno}:{exc.colno}: invalid JSON"
        ) from exc

    root = _object(data, "workflows.json")
    _check_keys(root, required={"workflows"}, optional=set(), path="workflows.json")
    raw_workflows = root["workflows"]
    if not isinstance(raw_workflows, list) or not raw_workflows:
        raise WorkflowDefinitionError("workflows.json.workflows must be a non-empty array")

    workflows = tuple(
        _parse_workflow(value, f"workflows.json.workflows[{index}]")
        for index, value in enumerate(raw_workflows)
    )
    versions: set[tuple[str, int]] = set()
    for workflow in workflows:
        version = (workflow.id, workflow.workflow_version)
        if version in versions:
            raise WorkflowDefinitionError(
                f"duplicate workflow version for {workflow.id!r}: {workflow.workflow_version}"
            )
        versions.add(version)

    return WorkflowCatalogue(workflows)


def _parse_workflow(value: object, path: str) -> WorkflowDefinition:
    raw = _object(value, path)
    workflow_id = _identifier(raw.get("id"), f"{path}.id")
    path = f"{path} (workflow {workflow_id!r})"
    _check_keys(
        raw,
        required={"id", "workflow_version", "supported_parameters", "steps", "recovery_paths"},
        optional=set(),
        path=path,
    )
    version = raw["workflow_version"]
    if isinstance(version, bool) or not isinstance(version, int) or version < 1:
        raise WorkflowDefinitionError(f"{path}.workflow_version must be a positive integer")

    parameters = _identifier_list(raw["supported_parameters"], f"{path}.supported_parameters")
    _require_unique(parameters, f"{path}.supported_parameters", "supported parameter")

    raw_steps = raw["steps"]
    if not isinstance(raw_steps, list) or not raw_steps:
        raise WorkflowDefinitionError(f"{path}.steps must contain at least one step")
    steps = tuple(
        _parse_step(item, f"{path}.steps[{index}]") for index, item in enumerate(raw_steps)
    )
    step_ids = tuple(step.id for step in steps)
    _require_unique(step_ids, f"{path}.steps", "step id")

    completion_steps = [index for index, step in enumerate(steps) if step.completes_workflow]
    if completion_steps != [len(steps) - 1]:
        raise WorkflowDefinitionError(f"{path}.steps must have exactly one final completion step")
    milestone_ids = tuple(milestone for step in steps for milestone in step.milestones)
    _require_unique(milestone_ids, f"{path}.steps.milestones", "milestone")

    raw_recovery_paths = raw["recovery_paths"]
    if not isinstance(raw_recovery_paths, list):
        raise WorkflowDefinitionError(f"{path}.recovery_paths must be an array")
    recovery_paths = tuple(
        _parse_recovery(item, f"{path}.recovery_paths[{index}]")
        for index, item in enumerate(raw_recovery_paths)
    )
    _require_unique(
        tuple(recovery.id for recovery in recovery_paths),
        f"{path}.recovery_paths",
        "recovery path id",
    )
    triggers = [(recovery.from_step_id, recovery.trigger_id) for recovery in recovery_paths]
    if len(triggers) != len(set(triggers)):
        raise WorkflowDefinitionError(f"{path}.recovery_paths contains a duplicate source/trigger")
    for index, recovery in enumerate(recovery_paths):
        recovery_path = f"{path}.recovery_paths[{index}]"
        if recovery.from_step_id not in step_ids:
            raise WorkflowDefinitionError(
                f"{recovery_path}.from_step_id references an unknown step"
            )
        if recovery.target_step_id not in step_ids:
            raise WorkflowDefinitionError(
                f"{recovery_path}.target_step_id references an unknown step"
            )

    return WorkflowDefinition(
        id=workflow_id,
        workflow_version=version,
        supported_parameters=parameters,
        steps=steps,
        recovery_paths=recovery_paths,
    )


def _parse_step(value: object, path: str) -> WorkflowStep:
    raw = _object(value, path)
    _check_keys(
        raw,
        required={"id", "action_id", "expected_outcome_id", "milestones"},
        optional={"completes_workflow"},
        path=path,
    )
    completion = raw.get("completes_workflow", False)
    if not isinstance(completion, bool):
        raise WorkflowDefinitionError(f"{path}.completes_workflow must be a boolean")
    return WorkflowStep(
        id=_identifier(raw["id"], f"{path}.id"),
        action_id=_identifier(raw["action_id"], f"{path}.action_id"),
        expected_outcome_id=_identifier(raw["expected_outcome_id"], f"{path}.expected_outcome_id"),
        milestones=_identifier_list(raw["milestones"], f"{path}.milestones"),
        completes_workflow=completion,
    )


def _parse_recovery(value: object, path: str) -> RecoveryPath:
    raw = _object(value, path)
    _check_keys(
        raw,
        required={"id", "from_step_id", "trigger_id", "target_step_id"},
        optional=set(),
        path=path,
    )
    return RecoveryPath(
        id=_identifier(raw["id"], f"{path}.id"),
        from_step_id=_identifier(raw["from_step_id"], f"{path}.from_step_id"),
        trigger_id=_identifier(raw["trigger_id"], f"{path}.trigger_id"),
        target_step_id=_identifier(raw["target_step_id"], f"{path}.target_step_id"),
    )


def _object(value: object, path: str) -> Mapping[str, object]:
    if not isinstance(value, dict) or not all(isinstance(key, str) for key in value):
        raise WorkflowDefinitionError(f"{path} must be an object with string keys")
    return value


def _check_keys(
    value: Mapping[str, object], required: set[str], optional: set[str], path: str
) -> None:
    missing = required - value.keys()
    unknown = value.keys() - required - optional
    if missing:
        raise WorkflowDefinitionError(
            f"{path} is missing required fields: {', '.join(sorted(missing))}"
        )
    if unknown:
        raise WorkflowDefinitionError(f"{path} has unknown fields: {', '.join(sorted(unknown))}")


def _identifier(value: object, path: str) -> str:
    if not isinstance(value, str) or _IDENTIFIER.fullmatch(value) is None:
        raise WorkflowDefinitionError(f"{path} must be a valid identifier")
    return value


def _identifier_list(value: object, path: str) -> tuple[str, ...]:
    if not isinstance(value, list):
        raise WorkflowDefinitionError(f"{path} must be an array")
    return tuple(_identifier(item, f"{path}[{index}]") for index, item in enumerate(value))


def _require_unique(values: tuple[str, ...], path: str, label: str) -> None:
    if len(values) != len(set(values)):
        raise WorkflowDefinitionError(f"{path} contains a duplicate {label}")
