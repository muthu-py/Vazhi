from typing import cast

import pytest

from vazhi.modules.dictation_assistance.public import DictationAction, DictationField
from vazhi.modules.guidance.public import (
    GuidanceAction,
    GuidanceInstructionKind,
    GuidanceRequest,
    GuidanceRequestError,
    GuidanceTemplateError,
    GuidanceVariant,
    render_guidance,
)
from vazhi.modules.user_preferences.public import LanguageCode


@pytest.mark.parametrize("action", list(GuidanceAction))
def test_workflow_action_renders_one_instruction(action: GuidanceAction) -> None:
    result = render_guidance(
        GuidanceRequest(GuidanceInstructionKind.ACTION, LanguageCode.EN_IN, action_id=action)
    )

    assert result.text.strip()
    assert result.language is LanguageCode.EN_IN


@pytest.mark.parametrize("language", list(LanguageCode))
@pytest.mark.parametrize("action", list(GuidanceAction))
@pytest.mark.parametrize("variant", list(GuidanceVariant))
def test_workflow_actions_render_in_each_language(
    language: LanguageCode, action: GuidanceAction, variant: GuidanceVariant
) -> None:
    result = render_guidance(
        GuidanceRequest(GuidanceInstructionKind.ACTION, language, variant, action_id=action)
    )

    assert result.text.strip()
    assert result.language is language


@pytest.mark.parametrize("language", list(LanguageCode))
def test_templates_exist_for_each_supported_language(language: LanguageCode) -> None:
    result = render_guidance(GuidanceRequest(GuidanceInstructionKind.CLARIFICATION, language))

    assert result.text.strip()
    assert result.language is language


@pytest.mark.parametrize(
    ("field", "action"),
    [(field, action) for field in DictationField for action in DictationAction],
)
def test_each_dictation_action_renders_for_the_selected_field(
    field: DictationField, action: DictationAction
) -> None:
    result = render_guidance(
        GuidanceRequest(
            GuidanceInstructionKind.DICTATION,
            LanguageCode.EN_IN,
            dictation_field=field,
            dictation_action=action,
        )
    )

    labels = {
        DictationField.RECIPIENT: "recipient",
        DictationField.SUBJECT: "subject",
        DictationField.MESSAGE: "message",
        DictationField.DESTINATION: "destination",
        DictationField.ORIGIN: "starting location",
    }
    assert labels[field] in result.text.lower()


@pytest.mark.parametrize("language", list(LanguageCode))
@pytest.mark.parametrize("field", list(DictationField))
@pytest.mark.parametrize("action", list(DictationAction))
@pytest.mark.parametrize("variant", list(GuidanceVariant))
def test_dictation_keys_render_in_each_language(
    language: LanguageCode,
    field: DictationField,
    action: DictationAction,
    variant: GuidanceVariant,
) -> None:
    result = render_guidance(
        GuidanceRequest(
            GuidanceInstructionKind.DICTATION,
            language,
            variant,
            dictation_field=field,
            dictation_action=action,
        )
    )

    assert result.text.strip()
    assert result.language is language


def test_simplified_variant_is_distinct_and_repeat_reuses_the_same_request() -> None:
    request = GuidanceRequest(
        GuidanceInstructionKind.ACTION, LanguageCode.EN_IN, action_id=GuidanceAction.COMPOSE_EMAIL
    )
    standard = render_guidance(request)
    simplified = render_guidance(
        GuidanceRequest(
            GuidanceInstructionKind.ACTION,
            LanguageCode.EN_IN,
            variant=GuidanceVariant.SIMPLIFIED,
            action_id=GuidanceAction.COMPOSE_EMAIL,
        )
    )

    assert standard.text != simplified.text
    assert render_guidance(request) == standard


def test_recovery_uses_action_specific_guidance() -> None:
    result = render_guidance(
        GuidanceRequest(
            GuidanceInstructionKind.RECOVERY,
            LanguageCode.EN_IN,
            action_id=GuidanceAction.ENTER_RECIPIENT,
        )
    )

    assert "recipient" in result.text.lower()


def test_completion_acknowledges_report_without_claiming_observation() -> None:
    result = render_guidance(
        GuidanceRequest(GuidanceInstructionKind.COMPLETION, LanguageCode.EN_IN)
    )

    assert "reported" in result.text.lower()
    assert "verified" not in result.text.lower()


def test_expected_response_identifier_is_passed_through_unchanged() -> None:
    result = render_guidance(
        GuidanceRequest(
            GuidanceInstructionKind.ACTION,
            LanguageCode.EN_IN,
            action_id=GuidanceAction.OPEN_GMAIL,
            expected_response_id="gmail_open_reported",
        )
    )

    assert result.expected_response_id == "gmail_open_reported"


@pytest.mark.parametrize(
    "guidance_request",
    [
        GuidanceRequest(GuidanceInstructionKind.ACTION, LanguageCode.EN_IN),
        GuidanceRequest(
            GuidanceInstructionKind.DICTATION,
            LanguageCode.EN_IN,
            dictation_field=DictationField.MESSAGE,
        ),
        GuidanceRequest(
            GuidanceInstructionKind.CLARIFICATION,
            LanguageCode.EN_IN,
            action_id=GuidanceAction.OPEN_GMAIL,
        ),
    ],
)
def test_invalid_request_combinations_are_rejected(guidance_request: GuidanceRequest) -> None:
    with pytest.raises(GuidanceRequestError):
        render_guidance(guidance_request)


def test_invalid_runtime_enum_is_rejected() -> None:
    request = GuidanceRequest(
        cast(GuidanceInstructionKind, "unsupported"),
        LanguageCode.EN_IN,
    )

    with pytest.raises(GuidanceRequestError, match="kind"):
        render_guidance(request)


def test_locale_falls_back_to_english_for_a_missing_key(monkeypatch: pytest.MonkeyPatch) -> None:
    from vazhi.modules.guidance import guidance_renderer

    monkeypatch.setattr(
        guidance_renderer,
        "_load_locale",
        lambda language: (
            {"clarification": {"standard": "Please clarify."}}
            if language is LanguageCode.EN_IN
            else {}
        ),
    )
    request = GuidanceRequest(GuidanceInstructionKind.CLARIFICATION, LanguageCode.TA_IN)

    result = render_guidance(request)

    assert result.text == "Please clarify."
    assert result.language is LanguageCode.EN_IN


def test_missing_english_fallback_raises_template_error(monkeypatch: pytest.MonkeyPatch) -> None:
    from vazhi.modules.guidance import guidance_renderer

    monkeypatch.setattr(guidance_renderer, "_load_locale", lambda _language: {})

    with pytest.raises(GuidanceTemplateError, match="template"):
        render_guidance(GuidanceRequest(GuidanceInstructionKind.CLARIFICATION, LanguageCode.TA_IN))
