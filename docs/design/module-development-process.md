# Module development process

LLD-01 is the approved integration and placement baseline. It leaves detailed rules, signatures, schemas and tests to the relevant future module. The [approved Iteration 1 roadmap](../development/iteration-1/iteration-1-plan.md) governs order and supersedes the provisional dependency sequence on pp. 351–354. Check accepted predecessors and item eligibility in the [tracker](../development/iteration-1/iteration-1-progress.md).

1. Identify relevant approved requirements and confirm the module's responsibilities.
2. Finalize internal structure and define domain models and public contracts.
3. Specify classes, methods, functions, algorithms and business rules at the needed level of detail.
4. Identify module dependencies, error handling, API and storage integration.
5. Prepare unit, integration, contract and acceptance verification as applicable.
6. Discuss design and alternatives with the responsible developer, document the LLD using the [module plan template](../development/iteration-1/module-plan-template.md), and obtain explicit approval of the documented revision.
7. Implement the approved revision, test and verify integration.
8. Complete independent verification and resolve blocking findings. Record explicit human acceptance before dependent work. Update the tracker, requirements and any affected ADR through the approved deviation procedure.

```mermaid
flowchart LR
    Requirements --> Design["Discuss and document module LLD"]
    Design --> Approval["Explicit plan approval"]
    Approval --> Implementation
    Implementation --> Tests["Independent and integrated tests"]
    Tests --> Review["Independent verification"]
    Review --> Acceptance["Explicit human acceptance"]
    Acceptance --> Trace["Update tracker and traceability"]
```

## LLD-01 decisions

| ID | Subject | Decision | Rationale |
| --- | --- | --- | --- |
| LLD-D01 | Repository organization | GitHub monorepo | Independent app projects share CI, deployment and architecture |
| LLD-D02 | Backend source layout | backend/src/vazhi/ | Separate installable app code from tooling and tests |
| LLD-D03 | Frontend source layout | frontend/src/ | Keep the independently built browser client cohesive |
| LLD-D04 | Capability organization | Module-first | Group by reason to change |
| LLD-D05 | Internal module layering | Selective Clean Architecture | Match layers to responsibility and actual dependencies |
| LLD-D06 | Backend public boundary | public.py where needed | Expose supported Python module operations and types |
| LLD-D07 | Frontend public boundary | index.ts where needed | Expose the supported TypeScript module surface |
| LLD-D08 | Shared contracts | Minimal shared foundation and module-owned contracts | Preserve semantic ownership and limit global coupling |
| LLD-D09 | API contract source | Pydantic and OpenAPI | Separate transport and domain across languages |
| LLD-D10 | State ownership | Preserve approved logical owners | Keep behaviour with the module that owns its meaning |
| LLD-D11 | MVP state storage | Coordinated in-memory session repository | Commit related updates together while preserving ownership |
| LLD-D12 | State consistency | Per-session locks, interaction IDs and versions | Control concurrent, duplicate and stale writes |
| LLD-D13 | Dependency management | Explicit contracts and acyclic dependencies | Keep module internals and reverse dependencies private |
| LLD-D14 | Deferred modules | Documentation until implementation | Avoid placeholder code and speculative provider dependencies |
| LLD-D15 | Testing structure | Module-aligned tests and system integration | Verify both independent rules and actual collaboration |
| LLD-D16 | Documentation | Markdown, Mermaid and ADRs | Keep designs and rationale reviewable with source |
| LLD-D17 | Future persistence | PostgreSQL through storage contracts | Add durability without changing module authority |
| LLD-D18 | Development strategy | Incremental module-specific LLD, implementation and testing | Defer exact designs until the owning module and consumers are in scope |

Source pp. 315–319 and 351–357. See [codebase structure](codebase-structure.md), [ADR-0012](../architecture/adr/0012-incremental-module-development.md) and [iteration strategy](../development/iteration-strategy.md).
