"""Public M05 contract consumed by other backend modules."""

from vazhi.modules.goal_understanding.matcher import understand_goal
from vazhi.modules.goal_understanding.models import GoalStatus, GoalUnderstanding

__all__ = ["GoalStatus", "GoalUnderstanding", "understand_goal"]
