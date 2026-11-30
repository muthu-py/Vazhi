"""Public M11 contract consumed by other backend modules."""

from vazhi.modules.dictation_assistance.dictation_guidance import get_dictation_guidance
from vazhi.modules.dictation_assistance.models import (
    DictationAction,
    DictationContextError,
    DictationField,
    DictationGuidance,
)

__all__ = [
    "DictationAction",
    "DictationContextError",
    "DictationField",
    "DictationGuidance",
    "get_dictation_guidance",
]
