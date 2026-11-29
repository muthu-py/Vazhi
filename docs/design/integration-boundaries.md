# Integration boundaries

| Boundary | Authority and data exchanged | Planned verification |
| --- | --- | --- |
| Browser → API | Explicit user input and controls cross validated Pydantic transport. Browser receives projections and displays available actions. | Contract tests and stale/duplicate scenarios |
| Runtime modules | Consumers depend on public contracts. Navigation and verification return decisions/evidence assessments. M08 authorizes progression. | Import and module tests with boundary fakes |
| Session → storage | Session coordinates snapshot commits; modules keep logical ownership. Storage adapter provides physical consistency. | Atomic writes, lock release, expiry, and retention tests |
| Browser → speech provider | Audio coordinator uses M03 to speak guidance and cancel safely. | Device voice checks and browser playback tests |
| User → Wispr → focused app | User activates host dictation. Vazhi gets text only in its own focused input and submits only after review. | Windows testing, including proof external contents remain outside Vazhi |
| User → external app | User controls each action, including sending or submitting. | Real-app workflow walkthrough |
| Future screen/AI provider | Explicit capture consent and minimized context. Only validated evidence enters navigation/verification. | Consent revocation, unavailable evidence and failure fallback tests |

The frontend and backend composition roots wire current concrete dependencies. The actual scaffold boundary is same-origin health/readiness through API infrastructure. Module coordination, business DTOs and storage are documented integration points.

Service extraction requires a reason such as isolation or compute scaling, plus an explicit transport contract and failure model. Maintain durable-state and ownership semantics across that change.

Sources pp. 117–132, 162–171, 185–212 and 333–347. See [dependency rules](../architecture/module-dependencies.md) and [cross-cutting concerns](../architecture/cross-cutting-concerns.md).
