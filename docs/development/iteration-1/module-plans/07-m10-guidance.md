# M10 · Guidance — Module Plan

## Metadata

| Field | Value |
|---|---|
| Work item | 07 · Iteration 1 Phase I1-B |
| Module | M10 · Guidance |
| Revision | Draft 0.2 |
| Plan status | Approved Draft 0.2 |
| Objective | Render one clear localized instruction from approved guidance keys and language context using static templates. |
| Required inputs | M07 navigation decisions, M14 preference context, M11 dictation context, and expected response identifiers from the workflow/task caller. |
| Dependency status | M07, M14, and M11 are currently `IN VALIDATION`; their published contracts exist but independent validation/acceptance is pending. |
| Planning authorization | Owner explicitly authorized M10 planning ahead of these validations with “accept it then” after the sequencing conflict was explained. This is a planning-only deviation. |
| Implementation authorization | Granted by the project owner's explicit instruction “great implement it” after being informed M07, M14, and M11 remain in validation. This authorizes the scoped sequence deviation recorded as I1-DEV-01. |

## Requirements and scope

| Requirement | Priority | Planned behavior | Verification |
|---|---:|---|---|
| FR-10.01 | P0 | Convert normalized guidance cues derived from navigation/task decisions into understandable instructions. | Each supported key returns its approved localized template. |
| FR-10.02 | P0 | Provide static templates in English, Tamil, and Hindi. | Template checks cover `en-IN`, `ta-IN`, and `hi-IN` plus fallback. |
| FR-10.03 | P0 | Return one actionable instruction per request. | A request renders one string/template only, including dictation cues. |
| FR-10.04 | P0 | Support clarification and recovery wording. | Each cue renders a safe instruction without advancing or claiming observation. |
| FR-10.05 | P0 | Provide a simpler variant when the user reports difficulty. | Simplification selects a shorter approved template and does not change task state. |
| FR-10.06 | P0 | Provide an encouraging completion acknowledgement. | Completion wording acknowledges the user-reported result and never claims Vazhi observed Gmail/Maps. |
| FR-10.07 | P1 | Preference-based detail adaptation is deferred until an approved verbosity preference exists. | No inference from text size, contrast, or speech speed; revisit after M14's P1 verbosity contract is approved. |
| FR-10.08 | P2 | Dynamic/context-aware generation remains deferred. | Not applicable to this work item. |

M10 owns wording and localization only. M07 proposes navigation; M08 will authorize and coordinate guidance. M11 supplies field/action keys; M14 supplies the preferred language. M10 does not play speech, mutate task state, control Gmail/Maps, infer screen contents, or receive private field values. Browser speech and visible text lifecycle remain with frontend modules.

## Proposed low-level design

### Input and output contract

The approved architecture assigns CT-10 `GuidanceInstruction` to M10 but leaves its fields open. Draft 0.2 proposes an M10-owned immutable `GuidanceRequest` and `GuidanceInstruction`:

- `GuidanceRequest` contains a `GuidanceKind` (`ACTION`, `RECOVERY`, `CLARIFICATION`, `COMPLETION`, or `DICTATION`), a `LanguageCode` from M14, a `GuidanceVariant` (`STANDARD` or `SIMPLIFIED`), an optional allow-listed M06 action identifier, optional M11 field/action identifiers, and an optional opaque `expected_response_id` supplied by the workflow/task caller.
- `ACTION` and `RECOVERY` require one supported M06 action identifier; `DICTATION` requires exactly one M11 field/action pair; other kinds accept neither. Invalid combinations raise a typed request error. No arbitrary user text is part of the request.
- The composition/orchestration caller maps M07's proposal and M06 action/outcome identifiers to a guidance key, passes M14's language, and maps one M11 action at a time to a dictation key. M10 needs no imports into M07/M11/M14 internals.
- `GuidanceInstruction` contains exactly one localized `text`, its resolved `language`, and the unchanged optional `expected_response_id`. It does not carry evidence or authorize a transition.
- Repeat re-renders the same request key; M10 stores no current instruction. Simplification uses the `SIMPLIFIED` variant.

The allow-list covers all M06 action IDs for Gmail and Maps, the clarification/recovery/completion kinds, and M11 `DictationField` × `DictationAction` combinations. Unsupported keys raise a typed M10 error rather than generating free-form guidance.

### Templates and fallback

Bundle static UTF-8 resources for `en-IN`, `ta-IN`, and `hi-IN`, keyed by the allow-listed guidance key. Use the selected language when the key is present; if a translation is missing, fall back to its `en-IN` template and report the resolved language. If the key is missing in both, raise a typed template error. No LLM/provider or runtime template editing is used.

Templates contain no interpolated recipient, subject, message, destination, transcript, or other external-app value. Field meaning is expressed by fixed guidance keys and reviewed translations. Keep each template to one action, with spoken guidance approximately twelve words or fewer where practical. Native-speaker review is required for Tamil and Hindi wording before acceptance.

### Guidance semantics and safety

- A clarification key asks one focused question and does not imply task progress.
- Recovery wording directs the user to the supplied declared recovery action; M10 does not choose a recovery route.
- Simplification selects an approved shorter variant; repeat re-renders the same key. Neither operation owns or mutates task state.
- Completion wording acknowledges a user-reported outcome only (for example, “You reported that the routes are showing”). It never claims automatic verification.
- Dictation keys describe focus, user-operated host Wispr, review, and correction one action at a time. No key directs automated clicking, submission, or sending.

### Proposed file placement

```text
backend/src/vazhi/modules/guidance/
  __init__.py
  public.py
  models.py
  guidance_renderer.py
  templates/en-IN.json
  templates/ta-IN.json
  templates/hi-IN.json
backend/tests/unit/modules/guidance/
  test_guidance_renderer.py
docs/design/modules/m10-guidance.md
```

Keep the renderer pure after loading packaged resources. Do not add a repository, API endpoint, speech provider, generic localization framework, or new runtime dependency.

## Implementation and quality plan

Draft 0.2 is approved under the recorded I1-DEV-01 sequence deviation. Implement against the current public M06/M11/M14 contracts; revisit any mapping changed during their pending validation:

1. Write tests first for all supported decision/control/action keys, each supported language, missing-key fallback, missing English key errors, one-instruction output, simplification/repeat, expected-response pass-through, and completion provenance wording.
2. Implement the M10-owned immutable request/result/key types and deterministic static template renderer behind `public.py`.
3. Add the three UTF-8 locale resources and tests for supported keys, fallback and safe fixed-field substitution. Obtain native-speaker review of Tamil and Hindi wording before acceptance.
4. Update the module catalogue, M10 design notes, and FR-10 traceability only for behavior actually implemented. Do not implement M10 P1 verbosity adaptation in this revision.
5. Run backend Ruff, format, mypy, pytest/coverage, and regression gates. Record exact commands/results in the implementation report.
6. Independently validate contract use, translations, privacy, provenance, template completeness, and architecture; resolve blocking findings and request explicit owner acceptance.

Acceptance requires P0 FR-10.01–10.06 behavior, all required locale templates or safe fallback, exactly one action per result, no external-content interpolation, user-reported completion wording, no task mutation, public-boundary compliance, passing backend gates, native-speaker review, independent validation, and explicit owner acceptance. P1 FR-10.07 remains deferred pending its preference contract; P2 FR-10.08 stays deferred.

## Risks and open decisions

1. **Upstream validation:** Implementation is authorized out of sequence under I1-DEV-01. M07, M14, and M11 independent review/acceptance remains open and may change later integration mappings.
2. **P1 preference gap:** M14's approved contract has language, speech speed, text size, and contrast, but no verbosity/detail field; M14 Draft 0.1 explicitly deferred verbosity. M10 will not infer verbosity from unrelated accessibility settings. Decide this P1 contract with M14 before implementing FR-10.07.
3. **Template copy:** Exact Tamil/Hindi translations need native-speaker review. Automated key/fallback tests cannot establish clarity or regional quality.
4. **Caller mapping:** A later M08/session composition layer must map navigation, M06 action IDs, M14 language, and individual M11 action keys into `GuidanceRequest`; this plan adds no orchestration or session imports.

## Human approval and revision history

| Version | Changes | Discussed with | Explicit owner approval and evidence | Date |
|---|---|---|---|---|
| Draft 0.1 | Initial M10 scope, proposed input/output/key contract, localization fallback, safety boundaries, tests, and acceptance criteria. | Owner requested M10 while M07/M14/M11 are in validation; the impact was explained. | Planning-only sequence change APPROVED · Owner replied “accept it then”. | 2026-11-30 |
| Draft 0.2 | Clarified the discriminated request shape and repeat behavior; recorded authorization to implement M10 before upstream acceptance as I1-DEV-01. Requirements and functional scope are unchanged. | Owner was told implementation remained gated on M07/M14/M11 acceptance and replied “great implement it”. | APPROVED · Owner instruction authorizes Draft 0.2 and the scoped implementation sequence deviation. | 2026-11-30 |
