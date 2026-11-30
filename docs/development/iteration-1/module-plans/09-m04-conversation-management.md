# M04 · Conversation Management — Module Plan

## Metadata

| Field | Value |
|---|---|
| Work item | 09 · Iteration 1 Phase I1-C |
| Module | M04 · Conversation Management |
| Revision | Draft 0.1 |
| Plan status | Approved Draft 0.1 · implementation authorized |
| Objective | Maintain privacy-minimizing turn context, classify supported conversational intents deterministically, and route them to M05/M08 or the session coordinator without authorizing task progression. |
| Roadmap predecessors | 02 / M05 and 08 / M08 accepted; see tracker and their acceptance reports. |
| Responsible developer | Codex |

## Requirements, scope and ownership

| Requirement | Priority | Planned behavior | Verification |
|---|---:|---|---|
| FR-04.01 | P0 | Pass immutable conversation state between turns and update pending question/context using typed values. | Multi-turn tests preserve only intended state and leave input unchanged on failure. |
| FR-04.02 | P0 | Classify supported goals, confirmations, questions, controls, task responses, and ambiguous/unsupported turns. | Context-sensitive classification and precedence tests. |
| FR-04.03 | P0 | Return a typed routing decision for M05 goal understanding, M08 task controls, or session handling of task responses/clarification. | Public-contract tests verify route and collaborator calls. |
| FR-04.04 | P0 | Track the kind and identifier of an outstanding clarification without retaining the user's raw reply. | Pending-question lifecycle and unrelated-turn tests. |
| FR-04.05 | P0 | Interpret yes/no aliases only against a pending confirmation or expected response; otherwise classify safely. | Context matrix tests for affirmative/negative, absent context, and conflicting intent. |
| FR-04.06 | P0 | Support a small curated set of English, Tamil, Hindi, and established transliterated control/confirmation aliases. | Alias table tests per supported language and normalized spelling. |
| FR-04.07 | P0 | Route ambiguous or unsupported input to clarification/unsupported results and never create an M08 progression command from ambiguity. | Ambiguous, unknown, and malformed-state tests assert no M08 mutation/call. |
| FR-04.08 | P2 | Open-ended, context-aware conversation. | Deferred; no LLM or free-form conversation engine. |

**In scope.** M04-owned immutable `ConversationState`, pending-question/context types, `InteractionType` (CT-06), deterministic alias classification, public routing results, and routing through M05/M08 public contracts where the typed contract is already available. The conversation decision is a proposal; M08 alone authorizes task progression and Session owns persistence/commit.

**Out of scope.** REST schemas/endpoints, session storage/locking/replay/expiry (work item 10), task progression, evidence evaluation, workflow rules, generated/free-form responses, raw transcript history, external application automation, and FR-04.08. Do not add dependencies or alter accepted M05/M08 contracts without approval.

**Ownership boundaries.** M04 owns conversational context and routing. M05 owns goal interpretation; M08 owns task/control state transitions; Session owns coordinated state and transaction; M10 owns user-facing guidance. Cross-module calls use only `public.py`. Raw submitted text may pass through an operation as transient input, but is not copied into M04 state or logs.

## Proposed low-level design

### Module layout

```text
backend/src/vazhi/modules/conversation/
  __init__.py
  public.py
  models.py
  conversation_service.py
backend/tests/unit/modules/conversation/
  test_conversation_service.py
```

Use one small application service only if needed to coordinate M05/M08; keep classification and state transitions deterministic and side-effect free where possible. No repository, API layer, generic dialog framework, or alias resource loader is proposed.

### State and public contract

Proposed immutable state contains only typed context, such as an optional `PendingQuestion` (question kind and opaque/canonical identifier), the expected response kind, and an optional task identifier. It contains no submitted text, destination, email content, credentials, or transcript. `InteractionType` is M04-owned as required by CT-06. The public operation is proposed as:

```text
handle_turn(state: ConversationState, submitted_text: str, context: TurnContext) -> ConversationResult
```

`ConversationResult` contains the next state, a typed interaction classification, and a route/coordination request. Raw text is not returned or persisted by M04; collaborators receive only the minimum transient text needed for the current operation. Errors are typed and do not modify the input state.

### Classification and routing rules

1. Normalize using Unicode NFKC, case folding, and whitespace/punctuation normalization; match whole curated aliases, not arbitrary substring guesses.
2. Recognize explicit global safety/control commands before contextual yes/no interpretation. Interpret confirmation only when current context expects one.
3. With a pending question, classify a relevant reply as a clarification response and preserve the pending context until the caller supplies a typed resolution; do not assume a parameter value or advance M08.
4. With an active task, classify known controls for M08. Route an ordinary task response to Session for M09/M08 coordination; M04 does not parse evidence or call M09.
5. Without task/clarification context, route a possible new goal through M05. Map M05 matched, clarification, ambiguous, and unsupported results to typed M04 outcomes.
6. Any ambiguous or unsupported turn produces a safe clarification/unsupported outcome. M04 never turns uncertainty into a task control or progression signal.

Supported language aliases will be curated for English, Tamil, Hindi, Tanglish, and Hinglish only where listed in the plan's implementation fixtures. No translation, fuzzy matching, or generalized language detection is proposed.

### Open contract question requiring owner direction

M05's accepted public contract currently exposes `understand_goal(text, catalogue)`. It does not expose a parameter-continuation operation for a reply such as a destination after M04 has stored only a typed pending-question marker. Retaining and concatenating the original utterance would retain unnecessary user text; parsing the reply in M04 would take M05's responsibility. Before implementation, choose one:

1. **Preferred:** keep M04 limited to classifying/routing clarification replies; item 10/session integration or a separately approved M05 contract change resolves the typed pending question.
2. Approve a narrow M05 public-contract extension for parameter clarification, with its own scope/plan impact and tests.

Draft 0.1 assumes option 1 and will not claim that M04 extracts a clarified parameter. This means the response can be safely routed and context maintained, while end-to-end parameter completion remains dependent on a future approved contract/integration decision.

## Implementation and quality plan

After explicit approval of this exact plan revision:

1. Add focused tests first for each requirement, context precedence, supported aliases/locales, state immutability, malformed context, collaborator failures, and absence of raw text in state/results/logging.
2. Implement the minimum immutable types and deterministic conversation service behind `public.py`; call only M05/M08 public contracts and leave task responses to Session coordination.
3. Add contract-level tests with accepted M05/M08 collaborators and narrow fakes only for Session behavior not yet implemented; clearly label that boundary as not integrated.
4. Update the M04 module design, catalogue, FR-04 traceability, tracker, implementation report, and independent validation report.
5. Run applicable backend quality gates: `uv run --locked ruff check .`, `uv run --locked ruff format --check .`, `uv run --locked mypy`, focused M04 pytest with coverage, and full backend `uv run --locked pytest --cov`.
6. Request independent code/architecture/privacy review, resolve blocking findings, then await explicit owner acceptance.

Acceptance requires P0 FR-04.01–.07 behavior, safe contextual classification, only approved aliases, deterministic routing, no raw conversation retention/logging, zero M04 task-progression authority, public-boundary compliance, passing applicable checks, independent validation, and explicit owner acceptance. FR-04.08 stays deferred.

## Risks and open decisions

- **Clarification continuation:** the M05 public contract cannot currently consume a standalone parameter answer. Draft 0.1 explicitly avoids raw-history retention and defers parameter resolution as described above.
- **Alias scope:** a curated command vocabulary is deterministic but will not understand arbitrary phrasings. Add aliases only when tied to supported requirements and reviewed fixtures.
- **Session integration:** M04 can be tested as a pure/public module before item 10, but session persistence and API behavior remain unverified until item 10.
- **Language identification:** aliases are matched explicitly; M04 will not infer a user's preferred language or override M14.

## Human approval and revision history

| Version | Changes | Discussed with | Explicit owner approval and evidence | Date |
|---|---|---|---|---|
| Draft 0.1 | Initial scope, deterministic turn routing, typed context, privacy boundary, tests, and M05 clarification-contract question. | Prepared after owner requested “implement m4”; predecessor eligibility and missing plan gate were checked. | Owner explicitly approved Draft 0.1 (“approved”), authorizing implementation. | 2026-11-30 |
