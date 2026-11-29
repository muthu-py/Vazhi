# System constraints

These 13 constraints apply to the plan and provide scope guardrails for every module design. See [acceptance criteria](acceptance-criteria.md) and [traceability](requirements-traceability.md).

| ID | Constraint | Source |
| --- | --- | --- |
| SC-01 | Wispr Flow must be the primary voice input mechanism. | p. 310 |
| SC-02 | No simulated Gmail or Google Maps interfaces in the actual product. | p. 311 |
| SC-03 | No autonomous external application execution. | p. 311 |
| SC-04 | No mandatory LLM dependency in the initial MVP. | p. 311 |
| SC-05 | No screen capture or automatic screen verification in the initial iteration. | p. 311 |
| SC-06 | No mandatory database for initial MVP startup. | p. 311 |
| SC-07 | Persistent database is mandatory as the product evolves. | p. 311 |
| SC-08 | No assumed undocumented Wispr SDK or API. | p. 311 |
| SC-09 | No duplicated authoritative business state in the frontend. | p. 311 |
| SC-10 | No mandatory Kubernetes infrastructure for the hackathon. | p. 311 |
| SC-11 | No mandatory secret API keys for core functionality. | p. 311 |
| SC-12 | No fabricated implementation, performance or impact claims. | p. 311 |
| SC-13 | Maintain compatibility with approved HLD and technology decisions. | p. 311 |
