"""Immutable models for navigation inputs and proposals."""

from dataclasses import dataclass
from enum import StrEnum

from vazhi.modules.workflow_definition.public import WorkflowDefinition


class NavigationContextError(ValueError):
    """Raised when supplied workflow or navigation context is inconsistent."""


class NavigationSignal(StrEnum):
    """Caller-normalized result used by the navigation policy."""

    ADVANCE_CONFIRMED = "advance_confirmed"
    CLARIFICATION_REQUIRED = "clarification_required"
    RECOVERY_REPORTED = "recovery_reported"


class NavigationAction(StrEnum):
    """Action proposed for the task orchestrator to consider."""

    ADVANCE = "advance"
    RECOVER = "recover"
    CLARIFY = "clarify"
    NO_ACTION = "no_action"


@dataclass(frozen=True, slots=True)
class NavigationContext:
    workflow: WorkflowDefinition
    current_step_id: str
    signal: NavigationSignal
    trigger_id: str | None = None


@dataclass(frozen=True, slots=True)
class NavigationDecision:
    action: NavigationAction
    target_step_id: str | None = None
    recovery_path_id: str | None = None
