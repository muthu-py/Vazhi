# M14 · User Preferences

## Approved contract

The approved plan is [M14 Draft 0.1](../../development/iteration-1/module-plans/03-m14-user-preferences.md). The backend module owns immutable preference values and validation; the consuming Session capability will retain the active session's validated value and return it as the authoritative projection.

| Field | Valid values | Default |
|---|---|---|
| `language` | `en-IN`, `ta-IN`, `hi-IN` | `en-IN` |
| `speech_speed` | Finite number from `0.7` through `1.2`, inclusive | `1.0` |
| `text_size_px` | `22`, `26`, or `30` CSS px | `22` |
| `high_contrast` | Boolean | `false` |

The standard presentation must continue to meet the normal text contrast minimum of 4.5:1. M14 stores the high-contrast preference; frontend color tokens and rendering are outside this backend implementation.

## Public API

`public.py` exposes `LanguageCode`, immutable `UserPreferences`, `DEFAULT_PREFERENCES`, `default_preferences()`, `validate_preferences(...)`, and `PreferenceValidationError`. Validation reports the invalid field and rejects unsupported language codes, out-of-range or non-finite speech speeds, unsupported text sizes, and non-boolean contrast values.

## Ownership and limits

M14 contains defaults and validation only. It adds no API, persistence, frontend UI, or session store. Session/API integration will consume the validated backend value later; M14 does not claim active-session retention until that integration exists. P1 instruction verbosity and P2 cross-session persistence and individualized profiles remain out of scope.

## Verification

Unit tests cover defaults, all supported language codes, both speech-speed boundaries, all text sizes, a valid high-contrast change, invalid inputs for every setting, and immutability. See the [M14 implementation report](../../development/iteration-1/reports/03-m14-implementation.md).
