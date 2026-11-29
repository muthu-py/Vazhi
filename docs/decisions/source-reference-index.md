# Source reference index

The pasted engineering brief controls Iteration 0. The attached `vazhipdfexport.pdf` is the chronological design reference. Later user-approved choices take precedence over earlier proposals. This repository stores the engineering synthesis. Page numbers below start at physical PDF page 1.

| PDF pages | Contents and significance |
| --- | --- |
| 1–19 | Older-adult digital literacy, voice-first independence, native Android and WhatsApp prototype, initial research references |
| 20–31 | Round 2 constraints and platform variants, guide-only boundary, early hybrid proposal |
| 32–46 | Transition to real Windows applications and the Dockerized browser companion |
| 47–70 | Product flow, F01–F100 catalogue, U01–U06 candidates and early screen-aware examples |
| 71–81 | Deterministic MVP proposal and subsequent screen capture deferral, real Gmail/Maps and user-reported steps |
| 82–96 | Fifteen module boundaries, nine cross-cutting concerns and initial MVP allocation |
| 96–116 | HLD-01, modular monolith and evidence-based extraction |
| 117–132 | HLD-02, Clean Architecture and selective adapters |
| 133–162 | HLD-03, client/backend allocation and later Wispr-first refinement |
| 162–171 | HLD-04, REST, direct calls and selective local events |
| 171–185 | HLD-05, ownership and the explicit decision to require future persistence |
| 185–212 | HLD-06, DF-01–11, user reports and product data boundaries |
| 213–234 | HLD-07, private backend, Compose-first startup and deployment evolution |
| 235–271 | TS-01–04, frontend, backend, host voice and deterministic technology |
| 272–291 | TS-05–07, database/storage, testing, quality and DevOps |
| 292–301 | FR-01–16 and P0/P1/P2, including the P2 mandatory durability requirement |
| 301–302 | UC-01–03 and example confirmation/control aliases |
| 302–311 | NFR-01–15, proposed engineering targets and SC-01–13 |
| 311–313 | Requirements summary and visible export limits described below |
| 314–319 | Transition to incremental module LLD and the scope of the integration baseline |
| 319–334 | Monorepo, module-first layouts and provisional filenames |
| 334–343 | CT-01–12, API contract pipeline, dependency diagram and matrices |
| 343–350 | State ownership, session storage, cross-cutting placement, testing and docs |
| 351–357 | Conventions, provisional ordering, scope limits and LLD-D01–18 |

## Historical alternatives and discrepancies

- **Platform.** Native Android/Kotlin, accessibility overlays and a WhatsApp-first APK match the original context (pp. 4–19). The accepted first platform moved to a Windows-hosted browser companion with Docker (pp. 32–46, 213–234).
- **Screen and reasoning.** Early MVP material discusses screen capture, dynamic reasoning and independent observation (pp. 25–70). Later decisions deferred these for deterministic workflows and user-reported outcomes (pp. 75–81, 185–212 and 297–301).
- **Speech.** Early references to the Speech Recognition module assumed browser recognition as a main input (pp. 83, 135, 146–150). The Wispr-first refinement sets M02 to Voice Input and treats browser recognition as optional (pp. 157–162 and 293).
- **Persistence.** Early versions presented persistent storage as optional. The user's later refinement made durable PostgreSQL storage mandatory as the product evolves (pp. 182–185, 272–275 and FR-16.08).
- **Iterations.** The fixed four-iteration suggestion on pp. 78–79 and provisional dependency order on pp. 351–354 never commit this scaffold to a detailed roadmap. Follow the brief's iteration decisions.
- **Counts.** Page 312 reports 129 FRs and 135 NFRs. Counting unique identifiers from the printed tables gives **130 FRs**, **134 NFRs** and **13 constraints**. The F catalogue contains **100** IDs.
- **Allocation.** The early summary on p. 134 displays four frontend, ten backend and one shared. The refined named list yields four frontend, ten backend and one shared when M14 is counted separately. Initial applicable scope is three frontend-only, eight backend-only and shared M14.
- **Export omissions.** On pp. 311–312 the interactive requirements filter shows “Current selection unavailable” and the printed MVP checklist has its title and copy control but no items. Some interactive diagrams/explorers likewise render only their frame or captions. The task lifecycle, manual confirmation, turn sequence and module collaboration diagrams on pp. 176, 195, 210 and 341 were visually inspected. Use the enumerated tables, visible HLD acceptance list and adjacent prose for recoverable decisions. The missing widget contents remain unverified.
- **LLD approval.** Page 357 labels LLD-01 as awaiting approval. The pasted brief explicitly establishes it as the accepted foundation baseline for this work.

See the [decision register](decision-register.md) and [requirements traceability](../requirements/requirements-traceability.md).

## Iteration 1 planning references

The pasted Iteration 1 governance prompt controls the scope of the repository changes and records owner approval of IP-06. It authorizes the master plan and governance only. The two exported conversations provide reference and historical evidence. Page numbers refer to physical PDF pages.

| Reference | Pages | Evidence |
| --- | --- | --- |
| `vazhi_ValidateIteration0-1plan.pdf` | 6–34, 40–43 | PS-01 skill selection/governance, installed inventory, static checks, licensing and live discovery findings |
| Same validation/planning export | 36–43 | Owner statements on Docker and GitHub push, independent check summaries, separation of fresh rebuild/remote CI/scans from prior checks |
| Same validation/planning export | 44–58 | Iteration 1 product scope and exclusion boundaries |
| Same validation/planning export | 59–84 | IP-02 and IP-03 dependency model, item order, milestones and progress |
| Same validation/planning export | 85–102 | IP-04 test strategy, quality targets, host testing and acceptance |
| Same validation/planning export | 102–106 | Skip fixed assignments, centralize architecture and acceptance, delegate detailed design and propose mandatory written plans |
| `vazhiite1planeg.pdf` | 1–12 | In-scope and deferred capabilities, use cases, architecture and final roadmap |
| Same master-plan export | 13–20 | Lifecycle, templates, required skills and governance |
| Same master-plan export | 21–28 | Tests, accessibility, host voice, privacy and acceptance |
| Same master-plan export | 29–32 | Zero initial progress, I1-D01–26 and the proposed M06 handoff |

The older export discusses fixed Codex/Antigravity roles as proposals. IP-05 intentionally skips permanent assignments. The master-plan export still shows IP-06 awaiting final approval. The current pasted brief expressly supplies that approval. These sources do not approve any specific module plan. See the [governance setup report](../development/iteration-1/reports/governance-setup-report.md) for checked evidence and remaining limitations.
