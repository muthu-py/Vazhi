"""Public M05 contract consumed by other backend modules."""

from vazhi.modules.goal_understanding.matcher import resolve_goal_parameter, understand_goal
from vazhi.modules.goal_understanding.models import GoalStatus, GoalUnderstanding

__all__ = ["GoalStatus", "GoalUnderstanding", "resolve_goal_parameter", "understand_goal"]
