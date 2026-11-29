# Agent Skills Ecosystem

Vazhi maintains 18 version-controlled project skills in `.agents/skills/` for use by Codex and Antigravity. The files encode architecture, accessibility, voice boundaries, safety/privacy and verification alongside third-party engineering references. Live discovery and activation require separate verification.

## Governance and Precedence

All agents follow the governance hierarchy in [AGENTS.md](../../AGENTS.md):

Apply the [instruction hierarchy](../../AGENTS.md#governance-hierarchy). The [Iteration 1 plan and governance](iteration-1/iteration-1-plan.md) and applicable approved work-item plans sit above skill recommendations. Keep the task-to-skill mapping in `AGENTS.md` as the controlling list.

Third-party skills provide patterns and checklists only; they never override Vazhi's approved stack, Clean Architecture boundaries, guide-only safety limits, or LLD approval gates.

## Installed Skills (18 Total)

### Custom Vazhi Skills (6)

| Skill | Version | Path | Purpose |
| --- | --- | --- | --- |
| `vazhi-architecture` | `1.1.0` | `.agents/skills/vazhi-architecture/` | HLD/LLD-01, public boundaries, state ownership and material architecture change approval |
| `vazhi-development-workflow` | `1.1.0` | `.agents/skills/vazhi-development-workflow/` | Item eligibility, written plans, explicit approval, verification and acceptance |
| `vazhi-accessible-ui` | `1.0.0` | `.agents/skills/vazhi-accessible-ui/` | Elderly (60+) UI: >=22px text, >=56px buttons, 80px mic, high contrast, one primary action, WCAG 2.2 AA |
| `vazhi-voice-interaction` | `1.0.0` | `.agents/skills/vazhi-voice-interaction/` | Host Wispr Flow (no SDK), explicit submit, typed fallback, browser TTS, audio coordination |
| `vazhi-safety-privacy` | `1.0.0` | `.agents/skills/vazhi-safety-privacy/` | Guide-only real Gmail/Maps, no simulated UIs, no OTP/email/raw audio storage, key-free startup |
| `vazhi-code-review` | `1.1.0` | `.agents/skills/vazhi-code-review/` | Approved plan checks, traceability, deviation detection and independent verification |

### Vendored External Skills (12)

Exact upstream repositories, paths, commit SHAs, licenses, supporting files, and local compatibility notes are recorded in [`.agents/skills.lock.json`](../../.agents/skills.lock.json).

| Skill directory | Source repository | Pinned commit | License | Notes |
| --- | --- | --- | --- | --- |
| `ui-ux-pro-max` | `nextlevelbuilder/ui-ux-pro-max-skill` | `968fb3156775cd86f2b2be8652fa25971b9ecacd` | MIT | Includes local `data/`, `references/`, and stdlib-only `scripts/search.py` |
| `web-design-guidelines` | `vercel-labs/agent-skills` | `5a37a6329fbad3666c3207392a6a7c0110e92efb` | Not specified upstream | Offline snapshot in `references/command.md` |
| `react-best-practices` | `vercel-labs/agent-skills` | `5a37a6329fbad3666c3207392a6a7c0110e92efb` | MIT (`SKILL.md` metadata) | Frontmatter `name` is `vercel-react-best-practices`; includes `rules/` |
| `python-patterns` | `affaan-m/ECC` | `4adeee6732a12d1540f49a4d50a38ce8c97f9a53` | MIT | Idiomatic Python 3, typing, EAFP, error patterns |
| `fastapi-patterns` | `affaan-m/ECC` | `4adeee6732a12d1540f49a4d50a38ce8c97f9a53` | MIT | FastAPI app factory, Pydantic v2, DI, `httpx` tests |
| `api-design` | `affaan-m/ECC` | `4adeee6732a12d1540f49a4d50a38ce8c97f9a53` | MIT | REST resource design, HTTP status codes, versioning |
| `python-testing` | `affaan-m/ECC` | `4adeee6732a12d1540f49a4d50a38ce8c97f9a53` | MIT | `pytest` fixtures, parametrization, mocking, async tests |
| `tdd-workflow` | `affaan-m/ECC` | `4adeee6732a12d1540f49a4d50a38ce8c97f9a53` | MIT | Patched locally to remove `$ECC_ROOT` script probe and require commit auth |
| `verification-loop` | `affaan-m/ECC` | `4adeee6732a12d1540f49a4d50a38ce8c97f9a53` | MIT | Six-phase build/type/lint/test/security/diff verification |
| `security-review` | `affaan-m/ECC` | `4adeee6732a12d1540f49a4d50a38ce8c97f9a53` | MIT | Security checklist + `cloud-infrastructure-security.md` |
| `e2e-testing` | `affaan-m/ECC` | `4adeee6732a12d1540f49a4d50a38ce8c97f9a53` | MIT | Playwright organization, POM, flakiness, CI patterns |
| `docker-patterns` | `affaan-m/ECC` | `4adeee6732a12d1540f49a4d50a38ce8c97f9a53` | MIT | Multi-stage Dockerfiles, Compose networking, hardening |

## Directory Structure

```text
.agents/
├── skills.lock.json
└── skills/
    ├── api-design/SKILL.md (+ LICENSE)
    ├── docker-patterns/SKILL.md (+ LICENSE)
    ├── e2e-testing/SKILL.md (+ LICENSE)
    ├── fastapi-patterns/SKILL.md (+ LICENSE)
    ├── python-patterns/SKILL.md (+ LICENSE)
    ├── python-testing/SKILL.md (+ LICENSE)
    ├── react-best-practices/SKILL.md (+ rules/, AGENTS.md, metadata.json, README.md)
    ├── security-review/SKILL.md (+ cloud-infrastructure-security.md, LICENSE)
    ├── tdd-workflow/SKILL.md (+ LICENSE)
    ├── ui-ux-pro-max/SKILL.md (+ data/, references/, scripts/, LICENSE)
    ├── vazhi-accessible-ui/SKILL.md
    ├── vazhi-architecture/SKILL.md
    ├── vazhi-code-review/SKILL.md
    ├── vazhi-development-workflow/SKILL.md
    ├── vazhi-safety-privacy/SKILL.md
    ├── vazhi-voice-interaction/SKILL.md
    ├── verification-loop/SKILL.md (+ LICENSE)
    └── web-design-guidelines/SKILL.md (+ references/command.md)
```

## Tool Compatibility

- **Codex and Antigravity:** The shared configuration uses root `AGENTS.md` and per-skill `SKILL.md` files. Verify actual workspace instruction and skill activation behavior in a fresh session of each IDE. If discovery or automatic activation is unavailable, explicitly read `AGENTS.md` and the task-specific skill files.

## Mandatory Task-to-Skill Mapping

| Task | Required skills |
| --- | --- |
| Module design & LLD | `vazhi-architecture`, `vazhi-development-workflow`, `api-design` (where applicable) |
| UI/UX design | `ui-ux-pro-max`, `vazhi-accessible-ui`, `web-design-guidelines` |
| Frontend implementation | `react-best-practices` (`vercel-react-best-practices`), `vazhi-architecture`, `vazhi-accessible-ui`, `vazhi-development-workflow` |
| Backend implementation | `python-patterns`, `fastapi-patterns`, `api-design`, `vazhi-architecture`, `vazhi-development-workflow` |
| Voice & conversation | `vazhi-voice-interaction`, `vazhi-safety-privacy`, plus applicable frontend/backend skills |
| Unit testing | `tdd-workflow`, `python-testing` (backend), `vazhi-code-review`, and [test strategy](../../docs/testing/test-strategy.md) (frontend Vitest/RTL) |
| Integration testing | `verification-loop`, `api-design` (where relevant), `vazhi-code-review` |
| End-to-end testing | `e2e-testing`, `web-design-guidelines`, `vazhi-accessible-ui`, `verification-loop` |
| Security & privacy review | `security-review`, `vazhi-safety-privacy` |
| Docker & deployment | `docker-patterns`, `verification-loop`, `vazhi-safety-privacy` |
| Final module acceptance | `vazhi-code-review`, `verification-loop`, `vazhi-development-workflow` |

## Mandatory Usage Process and Examples

Before starting any task, read `AGENTS.md`, identify the task row above, read only the mapped `SKILL.md` files (progressive disclosure—never load all 18 skills indiscriminately), confirm authorized scope/LLD approval, apply the constraints, run [quality gates](../testing/quality-gates.md), and report which skills were actually loaded and applied.

**Manual invocation / fallback.** If automatic skill activation is unavailable in a session, explicitly instruct the agent (or read directly):

```text
Read AGENTS.md and .agents/skills/vazhi-architecture/SKILL.md,
.agents/skills/vazhi-development-workflow/SKILL.md, and
.agents/skills/fastapi-patterns/SKILL.md before drafting the M06 LLD.
```

**Development and testing examples:**

- *Drafting a backend module LLD:* Load `vazhi-architecture`, `vazhi-development-workflow`, and `api-design`; map FR/NFR IDs and stop for explicit user approval before writing code.
- *Implementing a frontend page after LLD approval:* Load `react-best-practices`, `vazhi-architecture`, `vazhi-accessible-ui`, and `vazhi-development-workflow`; verify >= 22px guidance text, >= 56px touch targets, and `npm run lint && npm run typecheck && npm test && npm run build`.
- *Running acceptance checks:* Load `vazhi-code-review`, `verification-loop`, and `vazhi-development-workflow`; execute all commands in [quality gates](../testing/quality-gates.md) and classify any findings by severity.

## Security and Isolation

- Third-party skills are treated as supply-chain dependencies: pinned to exact Git commit SHAs, inspected before execution, and checked for unsafe shell scripts, network calls, or prompt-injection/override patterns.
- `ui-ux-pro-max` uses Python 3 standard library only (`scripts/search.py`) with local CSV datasets; `web-design-guidelines` uses its offline `references/command.md` snapshot without network fetches.
- `backend/Dockerfile` and `frontend/Dockerfile` build exclusively from `./backend` and `./frontend` contexts, so `.agents/` is never copied into production Docker images or bundled by Vite.

## Update and Rollback Procedure

Automatic skill updates are disabled (`"auto_update": false` in [`.agents/skills.lock.json`](../../.agents/skills.lock.json)). To update an external skill:

1. Inspect upstream changes between the pinned SHA in `.agents/skills.lock.json` and the candidate target commit.
2. Audit `SKILL.md`, references, and scripts for unsafe commands, network fetches, ECC/framework assumptions, or conflicts with `AGENTS.md`.
3. Re-vendor into `.agents/skills/<name>/`, reapply any documented compatibility notes, update `.agents/skills.lock.json` and this file, and re-run skill + Iteration 0 regression checks.
4. To roll back, restore `.agents/skills/<name>/` and `.agents/skills.lock.json` from the previous Git commit.

## Known Limitations

- `web-design-guidelines` has no explicit `LICENSE` file or frontmatter license field in its pinned upstream commit (`vercel-labs/agent-skills`).
- `react-best-practices` carries `name: vercel-react-best-practices` in `SKILL.md` frontmatter while residing in `.agents/skills/react-best-practices/`, and includes Next.js/SWR rules that do not apply to Vazhi's static Vite + TanStack Query frontend.
- `verification-loop` and `docker-patterns` mention ECC-specific conventions (`/verify`, `pyright`, `PostToolUse` hooks, ECC plugin harness) that are superseded by `AGENTS.md` and [quality gates](../testing/quality-gates.md).
- Dedicated live discovery and activation verification in both IDEs remains open. See the [prerequisite findings](../decisions/open-decisions-and-risks.md#iteration-1-prerequisite-findings) for the React naming mismatch and the Web Design Guidelines redistribution concern.
