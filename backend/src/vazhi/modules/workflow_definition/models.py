"""Immutable domain models for workflow definitions."""

from dataclasses import dataclass


class WorkflowDefinitionError(ValueError):
    """Raised when a packaged workflow catalogue is invalid."""


class WorkflowNotFoundError(LookupError):
    """Raised when a workflow or requested version is not in the catalogue."""


@dataclass(frozen=True, slots=True)
class WorkflowStep:
    id: str
    action_id: str
    expected_outcome_id: str
    milestones: tuple[str, ...]
    completes_workflow: bool = False


@dataclass(frozen=True, slots=True)
class RecoveryPath:
    id: str
    from_step_id: str
    trigger_id: str
    target_step_id: str


@dataclass(frozen=True, slots=True)
class WorkflowDefinition:
    id: str
    workflow_version: int
    supported_parameters: tuple[str, ...]
    steps: tuple[WorkflowStep, ...]
    recovery_paths: tuple[RecoveryPath, ...]

    @property
    def start_step_id(self) -> str:
        return self.steps[0].id

    @property
    def completion_step_id(self) -> str:
        return self.steps[-1].id


@dataclass(frozen=True, slots=True)
class WorkflowSummary:
    workflow_id: str
    workflow_version: int
    supported_parameters: tuple[str, ...]
