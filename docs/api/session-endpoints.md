# Session API

Use the local Vazhi origin and the default version prefix, `/api/v1`. Send `Content-Type: application/json` on POST and PUT. After creation, send the returned `access_token` in the `Authorization: Bearer` header on every route for that session. The token appears only in the creation response. Session responses use `Cache-Control: no-store`.

## Routes

| Method and path | Request | Success |
| --- | --- | --- |
| POST `/api/v1/sessions` | Empty JSON object. | 201 with `access_token`, the initial `session` projection, and a relative `Location` header. |
| GET `/api/v1/sessions/{session_id}` | Session bearer credential. | 200 with the current session projection. |
| DELETE `/api/v1/sessions/{session_id}` | Session bearer credential. | 204 and immediate removal of the session and its retry records. |
| POST `/api/v1/sessions/{session_id}/interactions` | Bearer credential plus `interaction_id`, `expected_state_version`, and `input`. | 200 with `interaction_id`, `interaction_type`, `route`, and updated `session`. |
| GET `/api/v1/sessions/{session_id}/preferences` | Session bearer credential. | 200 with `state_version` and `preferences`. |
| PUT `/api/v1/sessions/{session_id}/preferences` | Bearer credential plus `interaction_id`, `expected_state_version`, and `preferences` with all four fields. | 200 with updated `state_version` and `preferences`. |

The session projection includes `session_id`, `created_at`, `idle_timeout_seconds`, `state_version`, preferences, an optional pending question and feedback, and the current task when one exists. The task projection includes workflow ID and version, task ID, lifecycle state, current step ID, guidance and resolved language, confirmation prompt, expected response ID, available controls, recovery trigger IDs, and the latest verification when available. Task and conversation feedback are separate. An available control is a hint that can become stale as another request changes the session.

An active text-entry step may also include `dictation_cues`, an ordered array of `{text, language}` values to display one at a time. Other steps, paused tasks and terminal tasks return an empty array. Older projections without the field remain readable by the frontend. Displaying or listening to a cue submits no report and has no effect on task progress. A later guidance-producing interaction uses the current language preference.

`voice_commands` lists exact command aliases available in the current conversation and task state. A user-initiated browser capture may submit a finalized, matching command through the existing contextual text turn. M04 classifies it again, M09 evaluates any user-reported evidence, and M08 applies the transition. General Wispr dictation and typed input require explicit submission.

`progress` contains `current_step` (one-based), `completed_steps`, and `total_steps`. M08 counts steps in the current workflow order. Recovery can lower the count. Pausing or cancelling preserves the count. Only completed tasks have `completed_steps` equal to `total_steps`. Clients can read older projections without this field and omit the bar.

Preference fields are `language` (`en-IN`, `ta-IN`, or `hi-IN`), `speech_speed` (number from 0.7 through 1.2, inclusive), `text_size_px` (22, 26, or 30), and `high_contrast` (boolean). Defaults are `en-IN`, 1.0, 22, and false. They persist for the active session and apply to future guidance. Each new session starts with the defaults.

## Send a turn

For a new goal, post reviewed text. Give each submission a new lowercase UUIDv4 and use the latest session version. This example starts Gmail guidance in a newly created session.

```json
{
  "interaction_id": "c70629b5-cb92-4c6e-bd09-723777560de1",
  "expected_state_version": 0,
  "input": {
    "kind": "text",
    "text": "send email"
  }
}
```

When answering a current task prompt or using a task control, include `context` in the input with the projected `task_id` and current `step_id`. Text controls use the existing aliases for repeat, help, pause, resume, and cancel. An affirmative reply only applies to the current confirmation prompt. A Maps destination-only reply uses the outstanding destination question and needs no task context.

To submit a structured report, set `kind` to `report` and include the same task context. Use `evidence_kind` of `outcome_reported` with the projected expected response identifier, `recovery_trigger_reported` with a displayed recovery trigger identifier, or `uncertain` with the identifier omitted. User-reported evidence carries `user_reported` provenance. Send email content and addresses only through the real Gmail interface. Perform Maps actions in the real Google Maps interface.

## Retry and recover

Each accepted interaction or preference update advances the session version once. Resend the same body and interaction ID after a lost response. Exact retries return the original success, which may have an older version than a later GET. Reusing an ID with different valid content gives a conflict. When the session is still live, GET returns the latest authoritative projection. The same unavailable response covers an unknown, expired, terminated, or inaccessible session. Start a new session after restart or expiry.

| Status | Common codes | Client behavior |
| --- | --- | --- |
| 401 | `invalid_session_credentials` | Supply a valid bearer header. The response includes `WWW-Authenticate: Bearer`. |
| 404 | `session_unavailable` | Check the current session handle or start a new session. |
| 409 | `stale_state`, `invalid_task_context`, `interaction_conflict`, `session_mutation_limit` | Refresh and review the current step before creating a new interaction. Start a fresh session if the mutation limit is reached. A stale response includes `current_state_version`. |
| 413 or 415 | `request_too_large`, `unsupported_media_type` | Send uncompressed JSON up to 8 KiB. Reviewed text inputs are limited to 1,000 characters. |
| 422 | `invalid_request`, `invalid_preferences`, `invalid_interaction` | Correct the request fields and submit again. |
| 500 or 503 | `internal_error`, `session_capacity_reached`, `not_ready` | Try again. If the prior result is unknown, retry the same interaction ID and body. |

Sessions expire after 30 minutes of inactivity by default. Successful reads and new successful mutations renew the idle deadline. Exact retries do not renew it. The default capacity is 128 sessions and 256 accepted mutations per session. Reads, known replays, and termination still work at the per-session mutation limit. Workers hold separate in-memory state, so the local deployment uses one worker. [Environment settings](../deployment/environment-configuration.md) · [Technical endpoints](technical-endpoints.md)
