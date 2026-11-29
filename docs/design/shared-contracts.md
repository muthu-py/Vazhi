# Shared contracts

LLD-D06–D09 reserve shared foundations for types with genuine consumers. Module-owned types belong behind the owner's public contract. The transport contract maps business representations across Python and TypeScript. Iteration 0 adds only health and readiness response models and the consumed frontend health type.

| ID | Planned contract | Owner | Meaning |
| --- | --- | --- | --- |
| CT-01 | Goal | M05 | Structured representation of the user's intended outcome |
| CT-02 | Workflow | M06 | Definition of one supported task |
| CT-03 | WorkflowStep | M06 | Individual action and expected outcome |
| CT-04 | Task / Task Snapshot | M08 | Authoritative representation of task progress |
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

A future state-changing request conveys session identity, a unique interaction ID, expected state version, input/control and relevant task or step context. The corresponding response projects the authoritative revision, instruction, expected response, available actions and applicable error information. Same ID and same request replay the recorded result without advancing again. Same ID with changed contents is rejected. A new interaction with a stale version cannot mutate current state. Ignore old client responses that would overwrite a newer revision.

Sources pp. 334–340 and 343–347. See [state ownership](../architecture/state-ownership.md), [technical endpoints](../api/technical-endpoints.md) and [integration boundaries](integration-boundaries.md).
