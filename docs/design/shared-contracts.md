# Shared contracts

LLD-D06–D09 reserve shared foundations for types with genuine consumers. Module-owned types belong behind the owner's public contract. The transport contract maps business representations across Python and TypeScript. Iteration 0 adds only health and readiness response models and the consumed frontend health type.

| ID | Planned contract | Owner | Meaning |
| --- | --- | --- | --- |
| CT-01 | Goal | M05 | Structured representation of the user's intended outcome |
| CT-02 | Workflow | M06 | Definition of one supported task |
| CT-03 | WorkflowStep | M06 | Individual action and expected outcome |
| CT-04 | Task / Task Snapshot and Task Progress | M08 | Authoritative task state and read-only workflow ordinal, completed count and total count |
| CT-05 | TaskState | M08 | Valid lifecycle states |
| CT-06 | InteractionType | M04 | Classification of submitted input in conversation |
| CT-07 | NavigationDecision | M07 | Proposed action, clarification or recovery |
| CT-08 | VerificationEvidence | M09 | Evidence supplied for a specific step, with provenance |
| CT-09 | VerificationResult | M09 | Evaluation of the evidence against the expected outcome |
| CT-10 | GuidanceInstruction | M10 | User-facing instruction and expected response |
| CT-11 | UserPreferences | M14 | Language and accessibility settings |
| CT-12 | SessionSnapshot | Session supporting capability | Consistent current view of the coordinated session |

Potential shared types are SessionId, TaskId, InteractionId, WorkflowId, StepId, LanguageCode, StateVersion, a Clock contract for expiry/testing and common error representation. Use lightweight native types, dataclasses or enums where suitable. Exact fields, status codes, signatures and storage representations need module-specific approval.

## Contract pipeline

Python domain models → Pydantic API schemas → OpenAPI specification → TypeScript API representations → frontend application.

The frontend can hand-maintain small DTOs with compatibility checks. Consider code generation if the actual API makes manual synchronization costly. The technical API docs list the current contract.

## Interaction identity and versions

The Session API uses the coordinated CT-12 snapshot. Interaction and preference mutations convey session identity, a unique interaction ID, an expected session version and input. Task-directed interactions bind to the current task and step. The response projects the authoritative version, instructions, expected response, available actions and applicable errors. The same ID and request replay the original result. The same ID with different valid contents yields a conflict. A new interaction with a stale version cannot mutate the snapshot. Clients ignore old responses that would overwrite a newer version. [Session endpoints](../api/session-endpoints.md)

Sources pp. 334–340 and 343–347. See [state ownership](../architecture/state-ownership.md), [technical endpoints](../api/technical-endpoints.md) and [integration boundaries](integration-boundaries.md).
