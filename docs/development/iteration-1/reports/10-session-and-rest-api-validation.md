# Work Item 10 · Independent Backend Validation

## Scope and reviewer

- Reviewed the Item 10 working-tree changes on top of `e82bef9` on 2026-11-30. The owner approved Draft 0.1 and the separate I1-DEV-04 sequence exception. [Approved plan](../work-item-plans/10-session-and-rest-api-integration.md) · [Implementation report](10-session-and-rest-api-implementation.md)
- A separate, read-only reviewer, `/root/item10_review`, checked the implementation and runtime behavior at the ASGI boundary. Codex recorded the review and ran the separate native and deployment checks.
- Reviewer skills applied were `vazhi-code-review`, `vazhi-architecture`, `vazhi-development-workflow`, `vazhi-safety-privacy`, `verification-loop`, `security-review`, and `api-design`.

## Verified behavior

| Check | Procedure and observed evidence | Verdict |
| --- | --- | --- |
| Tests | From `backend/` with the workspace uv/Python cache environment, `& ../.vazhi-tools/bin/uv.exe run --locked --offline pytest tests/unit/session tests/integration/api tests/unit/modules/task_orchestration -q` passed 71 tests. `& ../.vazhi-tools/bin/uv.exe run --locked --offline pytest -q` passed all 489 tests. These include both complete backend workflow loops, replay, concurrency, adverse inputs, and declared recovery options. | PASS |
| FR-14.04 | An independent real-ASGI probe created two sessions, updated one with a valid M14 preference set, retrieved it and confirmed the other kept its defaults. The API suite verifies retention across interactions and task replacement, independent credentials, and reset for new or unavailable sessions. | PASS |
| Guidance and public API | The reviewer reproduced a journey from uncertain evidence to pause, preference update, resume and help. The current action rendered in Hindi after the update, with progress preserved. A real ASGI probe checked invalid Maps destinations and explicit replacement goals. OpenAPI pattern checks and cache guards passed. | PASS |
| Types, formatting, architecture | The reviewer ran `& ../.vazhi-tools/bin/uv.exe run --locked --offline ruff check .`, `ruff format --check .` and `mypy` with the same locked runner flags. All passed. The reviewer ran `& backend/.venv/Scripts/python.exe -` from the repository root to parse all 54 production source files and check public imports and inward dependencies, and inspected relationships for cycles. | PASS |
| Privacy and scope | Reviewed snapshot, replay, bearer and HTTP error handling. Verification carries user-reported provenance. Known-result replay retains the fixed response and keyed fingerprint. Technical and business ASGI tests passed. | PASS |
| Native and Compose runtime | The implementing agent ran the separate process and deployment checks recorded in the implementation report. The reviewer independently ran the ASGI checks above. | NOT TESTED by this reviewer |
| Frontend and real Gmail, Maps and Windows Wispr | These require downstream user-mediated tests. | NOT APPLICABLE to this backend review |

## Findings and verdict

- **Medium, resolved.** Validate the extracted Maps destination as well as the original reply in `goal_understanding/matcher.py`. Preserve clarification on non-place replies, and recognize an explicit supported replacement goal in `conversation/conversation_service.py`. Rechecked with negative and positive regression fixtures.
- **Medium, resolved.** Replace nonportable regex anchors in `api/v1/schemas/session.py`. OpenAPI patterns now compile with Python 3.12 and reject trailing newlines.
- **Medium, resolved.** Preserve the most recent actionable guidance in `task_orchestration/task_orchestrator.py` after uncertain evidence. Regression checks and the reviewer probe confirmed repeat, help and resume render that action in the selected language.
- **Low, resolved.** Apply `no-store` to session redirects and wrong-method responses as well as canonical successful and failed requests. Verified by integration tests.
- **Low, documented.** Invalid preference values receive 422 during validation. Reusing an ID with different valid content yields 409. [API retry semantics](../../../api/session-endpoints.md#retry-and-recover)

No Critical, High or remaining blocking code findings. **FR-14.04 is ready for explicit M14 owner acceptance.** Item 10 meets the independently checked backend requirements. The owner accepted M14 on 2026-11-30. The separate reviewer then confirmed technical acceptance of Item 10 and the I1-A, I1-B and I1-C phase exits under I1-DEV-05. The independent focused entry recheck `uv run --locked --offline pytest tests/unit/session tests/integration/api tests/unit/modules/dictation_assistance tests/unit/modules/user_preferences -q` passed 71 tests. [Tracker](../iteration-1-progress.md)
