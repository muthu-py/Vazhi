"""Pure deterministic navigation policy."""

from vazhi.modules.navigation.models import (
    NavigationAction,
    NavigationContext,
    NavigationContextError,
    NavigationDecision,
    NavigationSignal,
)


def decide_navigation(context: NavigationContext) -> NavigationDecision:
    """Propose an allowed next step, recovery, clarification, or no action."""
    if not isinstance(context.signal, NavigationSignal):
        raise NavigationContextError("signal must be a NavigationSignal")
    if context.trigger_id is not None and context.signal is not NavigationSignal.RECOVERY_REPORTED:
        raise NavigationContextError("trigger_id is valid only for a recovery signal")

    current_step_indexes = [
        index
        for index, step in enumerate(context.workflow.steps)
        if step.id == context.current_step_id
    ]
    if len(current_step_indexes) != 1:
        raise NavigationContextError("current step must identify exactly one workflow step")

    if context.signal is NavigationSignal.CLARIFICATION_REQUIRED:
        return NavigationDecision(NavigationAction.CLARIFY)

    if context.signal is NavigationSignal.RECOVERY_REPORTED:
        matching_paths = [
            path
            for path in context.workflow.recovery_paths
            if path.from_step_id == context.current_step_id
            and path.trigger_id == context.trigger_id
        ]
        if not matching_paths:
            return NavigationDecision(NavigationAction.CLARIFY)
        if len(matching_paths) > 1:
            raise NavigationContextError("recovery trigger matches multiple workflow paths")
        recovery_path = matching_paths[0]
        return NavigationDecision(
            NavigationAction.RECOVER,
            target_step_id=recovery_path.target_step_id,
            recovery_path_id=recovery_path.id,
        )

    next_step_index = current_step_indexes[0] + 1
    if next_step_index == len(context.workflow.steps):
        return NavigationDecision(NavigationAction.NO_ACTION)

    return NavigationDecision(
        NavigationAction.ADVANCE,
        target_step_id=context.workflow.steps[next_step_index].id,
    )
