# M14 · User Preferences — Module Plan

## Metadata

| Field | Value |
|---|---|
| Work item | 03 · Iteration 1 Phase I1-A |
| Module | M14 · User Preferences |
| Revision / status | Draft 0.1 · Approved |
| Objective | Define immutable backend preference values and validate supported settings. |
| Implementation scope | FR-14.01–FR-14.04 (P0); FR-14.05 verbosity is P1 and deferred. |
| Approval | Owner replied “yes do that” to the proposed settings and chat plan on 2026-11-30. |

## Approved settings

| Setting | Valid values | Default |
|---|---|---|
| Language | `en-IN`, `ta-IN`, `hi-IN` | `en-IN` |
| Speech speed | Inclusive numeric range `0.7`–`1.2` | `1.0` |
| Guidance text size | `22`, `26`, or `30` CSS px | `22` |
| High contrast | Boolean | `false` |

Standard contrast must still meet the project minimum of 4.5:1. The preference selects the high-contrast presentation mode; color tokens and rendering belong to the frontend.

## Design and boundaries

- M14 owns an immutable `UserPreferences` model, defaults, language codes, and field-specific validation errors behind `public.py`.
- The backend/session is authoritative. A later session/API integration stores the validated model and returns it as the client projection; this item adds no endpoint, persistence, or UI.
- Validation rejects unsupported languages, non-finite or out-of-range speech speeds, unsupported text sizes, and non-boolean contrast values.
- No new dependency. P1 verbosity, persistent preferences, and individualized profiles remain out of scope.

## Verification

- Unit tests cover defaults, valid boundary changes, each language, and invalid values for every setting.
- Run the backend Ruff, format, mypy, and pytest coverage gates after implementation.
- Independently review the module contract, boundary validation, and backend authority before requesting owner acceptance.

## Approval record

The owner approved this scope in chat: “yes do that” in response to the proposed defaults, valid values, backend authority, and no-UI/API/persistence boundary.

The owner subsequently approved the sequence exception [I1-DEV-04](../../../decisions/decision-register.md). The [Item 10 plan](../work-item-plans/10-session-and-rest-api-integration.md) covers FR-14.04 integration evidence while M14 remains in validation. Independently verify retention and record separate M14 owner acceptance before Item 10 acceptance.
