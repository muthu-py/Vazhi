# M14 · User Preferences

## Approved contract

M14 owns immutable preference values and validation. Session retains the active session's validated value and returns the authoritative projection through REST. [M14 Draft 0.1](../../development/iteration-1/module-plans/03-m14-user-preferences.md) · [Session API](../../api/session-endpoints.md)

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

M14 supplies defaults and validation. The Session capability owns temporary storage, expiry, and its API projection. Instruction verbosity, cross-session persistence, and individualized profiles remain deferred.

## Verification

Unit tests cover defaults, allowed settings, invalid inputs, and immutability. Item 10 verified retention across interactions and task replacement, isolated sessions, and reset for new sessions. Independent validation of FR-14.04 passed. The owner accepted M14 following the independent review. [M14 implementation report](../../development/iteration-1/reports/03-m14-implementation.md) · [Independent retention evidence](../../development/iteration-1/reports/10-session-and-rest-api-validation.md)
