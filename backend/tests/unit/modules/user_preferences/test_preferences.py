import pytest

from vazhi.modules.user_preferences.public import (
    LanguageCode,
    PreferenceValidationError,
    default_preferences,
    validate_preferences,
)


def test_defaults_meet_the_approved_accessibility_baseline() -> None:
    preferences = default_preferences()

    assert preferences.language is LanguageCode.EN_IN
    assert preferences.speech_speed == 1.0
    assert preferences.text_size_px == 22
    assert preferences.high_contrast is False


@pytest.mark.parametrize("language", list(LanguageCode))
def test_accepts_supported_languages(language: LanguageCode) -> None:
    preferences = validate_preferences(
        language=language.value,
        speech_speed=1.0,
        text_size_px=22,
        high_contrast=False,
    )

    assert preferences.language is language


@pytest.mark.parametrize("speech_speed", [0.7, 1.2])
def test_accepts_speech_speed_boundaries(speech_speed: float) -> None:
    preferences = validate_preferences(
        language="ta-IN",
        speech_speed=speech_speed,
        text_size_px=30,
        high_contrast=True,
    )

    assert preferences.speech_speed == speech_speed
    assert preferences.text_size_px == 30
    assert preferences.high_contrast is True


@pytest.mark.parametrize("text_size_px", [22, 26, 30])
def test_accepts_supported_text_sizes(text_size_px: int) -> None:
    preferences = validate_preferences(
        language="en-IN",
        speech_speed=1.0,
        text_size_px=text_size_px,
        high_contrast=False,
    )

    assert preferences.text_size_px == text_size_px


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("language", None),
        ("language", "fr-FR"),
        ("speech_speed", 0.69),
        ("speech_speed", 1.21),
        ("speech_speed", float("nan")),
        ("speech_speed", 10**1000),
        ("speech_speed", True),
        ("text_size_px", 21),
        ("text_size_px", 25),
        ("text_size_px", 22.0),
        ("text_size_px", True),
        ("high_contrast", "true"),
    ],
)
def test_rejects_invalid_preference_values(field: str, value: object) -> None:
    values: dict[str, object] = {
        "language": "en-IN",
        "speech_speed": 1.0,
        "text_size_px": 22,
        "high_contrast": False,
    }
    values[field] = value

    with pytest.raises(PreferenceValidationError, match=field):
        validate_preferences(**values)


def test_preferences_are_immutable() -> None:
    preferences = default_preferences()

    with pytest.raises((AttributeError, TypeError)):
        preferences.high_contrast = True  # type: ignore[misc]
