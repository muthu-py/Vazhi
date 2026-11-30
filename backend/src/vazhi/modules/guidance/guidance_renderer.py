"""Render static templates without retaining task or user data."""

import json
from functools import lru_cache
from pathlib import Path
from typing import Any, cast

from vazhi.modules.dictation_assistance.public import (
    DictationAction,
    DictationField,
    get_dictation_guidance,
)
from vazhi.modules.guidance.models import (
    GuidanceAction,
    GuidanceInstruction,
    GuidanceInstructionKind,
    GuidanceRequest,
    GuidanceRequestError,
    GuidanceTemplateError,
    GuidanceVariant,
)
from vazhi.modules.user_preferences.public import LanguageCode
from vazhi.modules.workflow_definition.public import WorkflowDefinition

_TEMPLATE_DIR = Path(__file__).parent / "templates"


@lru_cache(maxsize=len(LanguageCode))
def _load_locale(language: LanguageCode) -> dict[str, Any]:
    path = _TEMPLATE_DIR / f"{language.value}.json"
    return cast(dict[str, Any], json.loads(path.read_text(encoding="utf-8")))


def _validate_request(request: GuidanceRequest) -> None:
    if not isinstance(request.kind, GuidanceInstructionKind):
        raise GuidanceRequestError("Invalid guidance kind")
    if not isinstance(request.language, LanguageCode):
        raise GuidanceRequestError("Invalid guidance language")
    if not isinstance(request.variant, GuidanceVariant):
        raise GuidanceRequestError("Invalid guidance variant")
    has_action = request.action_id is not None
    has_dictation = request.dictation_field is not None or request.dictation_action is not None
    if request.kind in (GuidanceInstructionKind.ACTION, GuidanceInstructionKind.RECOVERY):
        if not has_action or has_dictation or not isinstance(request.action_id, GuidanceAction):
            raise GuidanceRequestError("Action and recovery requests require one supported action")
    elif request.kind is GuidanceInstructionKind.DICTATION:
        if (
            has_action
            or not isinstance(request.dictation_field, DictationField)
            or not isinstance(request.dictation_action, DictationAction)
        ):
            raise GuidanceRequestError("Dictation requests require one supported field and action")
    elif has_action or has_dictation:
        raise GuidanceRequestError("This guidance kind does not accept action keys")


def _template(data: dict[str, Any], request: GuidanceRequest) -> str | None:
    variant = request.variant.value
    if request.kind in (GuidanceInstructionKind.ACTION, GuidanceInstructionKind.RECOVERY):
        assert request.action_id is not None
        action_text = data.get("actions", {}).get(request.action_id.value, {}).get(variant)
        if action_text is None:
            return None
        if request.kind is GuidanceInstructionKind.RECOVERY:
            return cast(
                str | None, data.get("recovery", {}).get(variant, "").format(action=action_text)
            )
        return cast(str, action_text)
    if request.kind is GuidanceInstructionKind.DICTATION:
        assert request.dictation_field is not None
        assert request.dictation_action is not None
        field = request.dictation_field.value
        label = data.get("field_labels", {}).get(field)
        text = data.get("dictation", {}).get(request.dictation_action.value, {}).get(variant)
        return (
            cast(str | None, text.format(field=label))
            if label is not None and text is not None
            else None
        )
    return cast(str | None, data.get(request.kind.value, {}).get(variant))


def render_guidance(request: GuidanceRequest) -> GuidanceInstruction:
    """Render exactly one static instruction, falling back per key to en-IN."""
    _validate_request(request)
    text = _template(_load_locale(request.language), request)
    language = request.language
    if text is None and language is not LanguageCode.EN_IN:
        text = _template(_load_locale(LanguageCode.EN_IN), request)
        language = LanguageCode.EN_IN
    if not text:
        raise GuidanceTemplateError("Required guidance template is missing")
    return GuidanceInstruction(text, language, request.expected_response_id)


def render_step_dictation(
    workflow: WorkflowDefinition, step_id: str, language: LanguageCode
) -> tuple[GuidanceInstruction, ...]:
    """Render the established M11 cues for the supplied M06 step."""
    guidance = get_dictation_guidance(workflow, step_id)
    if guidance is None:
        return ()
    return tuple(
        render_guidance(
            GuidanceRequest(
                GuidanceInstructionKind.DICTATION,
                language,
                dictation_field=guidance.field,
                dictation_action=action,
            )
        )
        for action in guidance.actions
    )
