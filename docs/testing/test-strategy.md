# Test strategy

| Level | Current foundation | Future expansion |
| --- | --- | --- |
| Unit and frontend integration | Vitest, React Testing Library and user-event verify accessible startup, API success, failure and retry using isolated mock responses | Module-aligned rule, provider and state tests; use MSW if network scenarios justify it |
| Backend integration and contract | pytest, pytest-asyncio and HTTPX ASGI transport verify settings, actual lifecycle, JSON probes, logs and OpenAPI | Session consistency, DTO compatibility, domain rules, migrations and provider contracts |
| System | Playwright Chromium calls actual same-origin probes, loads the UI and runs axe | Real app workflow and Windows browser verification, with controllable provider boundaries |
| Manual | Protocols documented | Representative Windows hardware, host speech tools, real applications and elderly usability |

Run coverage through Vitest V8 and pytest-cov. Foundation percentages describe this small technical surface. Product coverage objectives apply to future application and domain logic. Functional implementation may use TestClient, unittest.mock and Testcontainers as appropriate.

The [approved IP-04 strategy](../development/iteration-1/iteration-1-plan.md#testing-integration-and-reliability) adds module-by-module contract, integration and regression gates, plus whole-phase and final verification. Record measured evidence and distinguish module targets from foundation smoke results.

Define test fixtures without private account data. Stress state transitions, stale and duplicate interactions, cancellation and recovery when modules are added. See [quality gates](quality-gates.md), [manual protocols](manual-testing-strategy.md) and [NFRs](../requirements/non-functional-requirements.md).
