# M06 · Workflow Definition — Module Plan

## Metadata

| Field | Value |
|---|---|
| Work item | 01 · Iteration 1 Phase I1-A |
| Module | M06 · Workflow Definition |
| Revision | Draft 0.1 |
| Plan status | Approved Draft 0.1 |
| Objective | Provide validated, read-only JSON workflows for the MVP Gmail and Google Maps tasks. |
| Predecessors | None; M06 is the first eligible Iteration 1 item. |
| Implementation authorization | Granted by the project owner's explicit instruction to start implementation after review of Draft 0.1. |

## Requirements and scope

### Requirements

| Requirement | Priority | Planned behavior | Verification |
|---|---:|---|---|
| FR-06.01 | P0 | Provide predefined Gmail and Google Maps workflows. | Both workflows load and are available through M06's public contract. |
| FR-06.02 | P0 | Store workflow definitions as declarative JSON. | Parse the packaged JSON definitions without runtime editing. |
| FR-06.03 | P0 | Define steps, milestones, and expected outcomes. | Validate step identifiers, outcome identifiers, and milestone identifiers. |
| FR-06.04 | P0 | Define permitted transitions and completion conditions. | The ordered steps define the normal path; each workflow has one final completion step; recovery paths define explicit alternate targets. |
| FR-06.05 | P0 | Define known recovery paths. | Recovery sources and targets refer to valid steps. |
| FR-06.06 | P0 | Validate definitions during application initialization. | Invalid catalogue data prevents startup and reports the workflow and field in error. |
| FR-06.07 | P0 | Allow additional workflows to use the catalogue without rewriting its loader. | A structurally valid definition using supported action/outcome identifiers can be added without changing loader logic. |
| FR-06.08 | P1 | Version workflows and preserve compatibility for active tasks. | After P0 behavior is stable, verify exact-version lookup and retention of a referenced version. |
| FR-06.09 | P2 | Dynamically manage the workflow catalogue. | Deferred; no runtime catalogue editing or persistence. |
| UC-01 | P0 | Guide the user through the real Gmail send flow. | Validate the workflow definition against the agreed user-mediated flow. |
| UC-02 | P0 | Guide the user through the real Maps public-transport flow. | Validate the workflow definition against the agreed user-mediated flow. |
| UC-03 | P0 | Support known recovery and stopping cases. | Confirm the definitions offer the agreed recovery routes; M06 does not interpret user reports or own task controls. |

### In scope

- A static, read-only catalogue of Gmail and Google Maps workflow definitions packaged as JSON.
- Validation of definitions before the application begins serving requests.
- A backend public contract for listing supported workflow/goal metadata and retrieving a workflow by identifier and, for P1, version.
- Workflow fields for supported parameter names, ordered steps, expected user-reported outcomes, milestones, completion, and explicit recovery routes.
- Integration of catalogue initialization in the application composition/bootstrap path.

### Out of scope and ownership boundaries

- No database, API endpoint, runtime workflow editing, workflow authoring UI, or persistent catalogue.
- No task/session progression or completion authorization; M08 owns those decisions.
- No classification of user reports; M09 assesses evidence and M07 selects among permitted routes.
- No conversation routing, task controls, or cancellation policy; M04/M08 own those behaviors.
- No localized instruction wording or speech; M10/M03 own those behaviors.
- No Gmail/Maps DOM access, screen observation, highlighting, external-app control, or storage of private email/destination values.
- M05 owns language aliases and matching. M06 publishes canonical workflow identifiers and supported parameter names only.

## Agreed workflow behavior

### Gmail

Open Gmail → compose → enter recipient → enter subject → enter message → review → user sends → user reports seeing Gmail's sent confirmation.

Known workflow-specific recovery: correct or re-enter an unclear/wrong recipient before sending; if the send result is unclear, ask the user to check and report what they see rather than assuming failure or prompting a resend. The user may cancel through the task controls.

### Google Maps

Open Maps → type destination in the search bar → select the intended result → open Directions → enter or confirm origin → choose public transport → user reports whether route options appear.

Known workflow-specific recovery: search again or correct a wrong destination; correct the origin; if no routes appear, offer a retry (starting with the origin) or let the user cancel. Do not invent or claim routes.

Generic repeat/help/cancel controls are not workflow-specific recovery edges. M04/M08/M10 handle those controls. M06 contains only the task-specific routes that alter which workflow step is current.

## Proposed low-level design

### Definition shape

The normal path is the order of entries in `steps`; its first entry is the start. This avoids repeating `start_step_id` and `allowed_next_step_ids` for the current linear workflows. Recovery definitions are declared once with a source and target step, rather than referenced from both the step and recovery object. The final step carries its completion marker, avoiding a second copy of its expected outcome in a separate completion object.

**Trade-off.** Array order becomes part of the workflow contract. This is the smallest representation for the currently linear MVP tasks. A future workflow with successful forward branches would need an explicitly approved transition representation; it is not added speculatively here.

```json
{
  "id": "maps.public_transport",
  "workflow_version": 1,
  "supported_parameters": ["destination"],
  "steps": [
    {
      "id": "open_maps",
      "action_id": "open_maps",
      "expected_outcome_id": "maps_open_reported",
      "milestones": []
    },
    {
      "id": "search_destination",
      "action_id": "search_destination",
      "expected_outcome_id": "destination_results_reported",
      "milestones": []
    },
    {
      "id": "select_destination",
      "action_id": "select_destination",
      "expected_outcome_id": "intended_destination_selected_reported",
      "milestones": ["destination_selected"]
    },
    {
      "id": "open_directions",
      "action_id": "open_directions",
      "expected_outcome_id": "directions_opened_reported",
      "milestones": []
    },
    {
      "id": "enter_origin",
      "action_id": "enter_origin",
      "expected_outcome_id": "origin_set_reported",
      "milestones": ["directions_configured"]
    },
    {
      "id": "choose_public_transport",
      "action_id": "choose_public_transport",
      "expected_outcome_id": "route_options_visible_reported",
      "milestones": ["routes_displayed"],
      "completes_workflow": true
    }
  ],
  "recovery_paths": [
    {
      "id": "search_again",
      "from_step_id": "search_destination",
      "trigger_id": "destination_not_found_reported",
      "target_step_id": "search_destination"
    },
    {
      "id": "wrong_destination",
      "from_step_id": "select_destination",
      "trigger_id": "wrong_destination_reported",
      "target_step_id": "search_destination"
    },
    {
      "id": "correct_origin",
      "from_step_id": "enter_origin",
      "trigger_id": "origin_incorrect_reported",
      "target_step_id": "enter_origin"
    },
    {
      "id": "no_routes_retry",
      "from_step_id": "choose_public_transport",
      "trigger_id": "no_routes_reported",
      "target_step_id": "enter_origin"
    }
  ]
}
```

The example is a proposal, not an approved contract. `supported_parameters` contains names, never user-provided values. `expected_outcome_id` describes a result the user may report; it is not screen evidence. `action_id`, `expected_outcome_id`, and `trigger_id` are stable identifiers consumed by later modules. Their vocabulary and any context needed by M10/M11 must be settled with those contract owners before acceptance; M06 does not interpret these identifiers.

### Validation rules

- Decode each packaged definition as JSON and validate required fields and identifier syntax.
- Require unique `(workflow_id, workflow_version)` pairs with positive integer versions; require unique step IDs, recovery IDs, and milestone IDs within each workflow version.
- Require at least one step, a non-empty step sequence, and exactly one `completes_workflow: true` marker on the final step.
- Require each recovery `from_step_id` and `target_step_id` to refer to steps in the same workflow.
- Require supported parameter names and action/outcome/trigger IDs to be non-empty. Require parameter names and workflow/step/recovery/milestone IDs to be unique in their respective scopes; action and outcome identifiers may be reused by multiple steps. M06 validates structure and references; it does not decide whether a user report satisfies an expected outcome.
- Allow recovery loops. The ordered normal path itself must reach the marked completion step.
- Reject duplicate `(workflow_id, workflow_version)` pairs. For P1, the latest version is the default for new tasks, while callers may retrieve an exact version for an already active in-memory task. No migration is required because sessions are not persisted across process restarts.
- If any definition is invalid, fail application initialization before serving requests and identify the workflow plus invalid field/reference. Do not expose partial catalogue state.

### Public contract and dependencies

- Publish consumed operations and M06-owned models only through `backend/src/vazhi/modules/workflow_definition/public.py`.
- Proposed operations: `list_supported_workflows() -> tuple[WorkflowSummary, ...]` and `get_workflow(workflow_id: str, version: int | None = None) -> WorkflowDefinition`. The first returns canonical IDs, current version, and supported parameter names for M05; the second returns the immutable workflow for M08 and other approved consumers. Unknown IDs or versions raise a typed M06 not-found error.
- Keep M06 independent of FastAPI, session storage, M05/M07/M08/M09/M10 internals, and external applications.
- Load and validate once during application composition/startup; expose an immutable catalogue afterward.
- No REST endpoint is added by M06. Session/API integration belongs to work item 10 in I1-C.

### Proposed file placement

```text
backend/src/vazhi/modules/workflow_definition/
  __init__.py
  public.py
  catalogue.py
  models.py
  workflows.json
backend/tests/unit/modules/workflow_definition/
  test_catalogue.py
```

Use the smallest internal structure that fits existing backend conventions. Do not add a repository, database layer, or generic workflow engine.

## Implementation and quality plan

After this plan is explicitly approved:

1. Add unit tests for valid Gmail/Maps definitions and each agreed invariant; observe failures before implementation where practical.
2. Implement the M06-owned typed definitions, JSON loading, reference/graph validation, and immutable public catalogue.
3. Add both workflow JSON definitions and verify their step order, expected outcomes, milestones, completion markers, and recovery routes against UC-01/UC-02/UC-03.
4. Wire catalogue validation into application initialization and test fail-fast behavior for invalid packaged definitions.
5. Run applicable backend gates from `docs/testing/quality-gates.md` after final edits, including Ruff, mypy, pytest/coverage, and API/foundation regression checks. Record actual commands and outcomes; do not claim unrun checks.
6. Request independent review, resolve blocking findings, write implementation and validation reports, and obtain explicit owner acceptance before M05 begins.

### Required test cases

- Both shipped workflow definitions load and are discoverable by their canonical IDs.
- Valid normal paths are ordered correctly and end at exactly one completion-marked step.
- Valid retry/recovery paths point to existing steps, including allowed loops.
- Reject invalid JSON, missing fields, empty steps, duplicate IDs/versions, malformed identifiers, missing completion marker, multiple or non-final completion markers, and unknown source/target steps.
- Reject undeclared/duplicate milestones and duplicate supported parameter names.
- Invalid catalogue fails initialization and does not expose a partially loaded catalogue.
- Adding a workflow definition that uses the existing action/outcome/trigger vocabulary requires no change to the loader.
- P1: retrieve an exact older workflow version while the process retains it; new goal resolution uses the latest version. Reject duplicate versions.

## Security, privacy, and reliability

- JSON resources contain workflow instructions and identifiers only; never include real email addresses, message bodies, credentials, OTPs, raw audio, or user-specific destinations.
- Workflow outcomes remain explicitly user-reported. M06 provides no screen observation or verification claim.
- Catalogue is immutable after initialization. Invalid configuration prevents startup rather than leaving an incomplete catalogue.
- No new third-party dependencies are proposed; use Python's standard JSON support and existing project validation tools.

## Risks and open decisions

1. **Action/outcome/trigger vocabulary:** Later M07/M09/M10/M11 designs must consume the M06 identifiers consistently. Their semantic contract and any contextual fields must be agreed before whole-MVP integration. This plan keeps identifiers opaque to M06.
2. **Goal/workflow identity:** For the MVP, one workflow ID also serves as the canonical goal ID. Split these only if a concrete second workflow for the same goal is approved.
3. **Version compatibility:** Proposed P1 rule is immutable integer versions, latest-by-default for new tasks and exact-version lookup for active in-memory tasks. No persistence or migration. Confirm this behavior in plan approval.
4. **Completion marker:** Proposed one completion marker on the final ordered step. M08 still authorizes task completion after M09 evaluates the user's report.

## Approval and revision history

| Version | Changes | Discussed with | Explicit owner approval and evidence | Date |
|---|---|---|---|---|
| Draft 0.1 | Records the agreed Gmail/Maps happy paths, recovery cases, and simplified JSON shape; adds proposed validation and test plan. | Project owner, Codex | Approved in chat: “great , start implementation” after review request for Draft 0.1. | 2026-11-30 |

**Approval evidence:** The project owner replied “great , start implementation” immediately after being asked to approve Draft 0.1 or list changes. This is recorded as approval of Draft 0.1.
