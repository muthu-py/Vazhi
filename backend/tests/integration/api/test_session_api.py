import asyncio
import json
from uuid import uuid4

import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient

from vazhi.bootstrap.application import create_app
from vazhi.core.config.settings import Settings

SESSIONS = "/api/v1/sessions"


@pytest_asyncio.fixture
async def client():
    app = create_app(Settings(debug=True))
    async with (
        app.router.lifespan_context(app),
        AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as http,
    ):
        yield http


async def new_session(client):
    response = await client.post(SESSIONS, json={})
    assert response.status_code == 201, response.text
    payload = response.json()
    snapshot = payload["session"]
    path = f"{SESSIONS}/{snapshot['session_id']}"
    assert response.headers["location"] == path
    assert response.headers["cache-control"] == "no-store"
    return path, {"Authorization": f"Bearer {payload['access_token']}"}, snapshot


def text_input(text, snapshot=None):
    result = {"kind": "text", "text": text}
    if snapshot is not None:
        task = snapshot["task"]
        result["context"] = {"task_id": task["task_id"], "step_id": task["current_step_id"]}
    return result


def report_input(snapshot, kind, identifier=None):
    task = snapshot["task"]
    result = {
        "kind": "report",
        "context": {"task_id": task["task_id"], "step_id": task["current_step_id"]},
        "evidence_kind": kind,
    }
    if identifier is not None:
        result["identifier"] = identifier
    return result


def mutation(snapshot, **fields):
    return {
        "interaction_id": str(uuid4()),
        "expected_state_version": snapshot["state_version"],
        **fields,
    }


async def turn(client, path, headers, snapshot, body):
    response = await client.post(
        f"{path}/interactions", headers=headers, json=mutation(snapshot, input=body)
    )
    assert response.status_code == 200, response.text
    return response.json()


@pytest.mark.asyncio
async def test_back_is_authoritative_and_replay_does_not_step_back_twice(client):
    path, headers, state = await new_session(client)
    state = (await turn(client, path, headers, state, text_input("send email")))["session"]
    state = (await turn(client, path, headers, state, text_input("yes", state)))["session"]
    state = (await turn(client, path, headers, state, text_input("yes", state)))["session"]
    command = mutation(state, input=text_input("back", state))
    response = await client.post(f"{path}/interactions", headers=headers, json=command)
    assert response.status_code == 200, response.text
    updated = response.json()["session"]
    assert updated["task"]["current_step_id"] == "compose_email"
    assert updated["task"]["progress"]["completed_steps"] == 1
    assert updated["task"]["verification"] is None
    replay = await client.post(f"{path}/interactions", headers=headers, json=command)
    assert replay.json() == response.json()
    assert (await client.get(path, headers=headers)).json() == updated
    stale = mutation(state, input=text_input("back", state))
    assert (
        await client.post(f"{path}/interactions", headers=headers, json=stale)
    ).status_code == 409


@pytest.mark.asyncio
async def test_session_access_preference_retention_and_cross_route_replay(client):
    path, headers, original = await new_session(client)
    other_path, other_headers, other = await new_session(client)
    assert path != other_path and headers != other_headers
    assert original["preferences"] == {
        "language": "en-IN",
        "speech_speed": 1,
        "text_size_px": 22,
        "high_contrast": False,
    }
    response = await client.get(path)
    assert response.status_code == 401
    assert response.headers["www-authenticate"] == "Bearer"
    denied = await client.get(path, headers=other_headers)
    assert denied.status_code == 404
    assert (await client.delete(path, headers=other_headers)).json() == denied.json()
    redirect = await client.get(path + "/", headers=headers)
    assert redirect.status_code == 307
    assert redirect.headers["cache-control"] == "no-store"
    wrong_method = await client.patch(path, headers=headers)
    assert wrong_method.status_code == 405
    assert wrong_method.headers["cache-control"] == "no-store"

    settings = {
        "language": "hi-IN",
        "speech_speed": 0.8,
        "text_size_px": 30,
        "high_contrast": True,
    }
    write = mutation(original, preferences=settings)
    invalid = mutation(original, preferences={**settings, "speech_speed": True})
    assert (
        await client.put(f"{path}/preferences", headers=headers, json=invalid)
    ).status_code == 422
    invalid["preferences"]["speech_speed"] = 9
    assert (
        await client.put(f"{path}/preferences", headers=headers, json=invalid)
    ).status_code == 422
    applied = await client.put(f"{path}/preferences", headers=headers, json=write)
    assert applied.status_code == 200, applied.text
    assert applied.json() == {"state_version": 1, "preferences": settings}
    cross_route = await client.post(
        f"{path}/interactions",
        headers=headers,
        json={
            "interaction_id": write["interaction_id"],
            "expected_state_version": 0,
            "input": text_input("send email"),
        },
    )
    assert cross_route.status_code == 409
    assert cross_route.json()["code"] == "interaction_conflict"
    active = (await turn(client, path, headers, applied.json(), text_input("ईमेल भेजो")))["session"]
    assert active["task"]["instruction"]["language"] == "hi-IN"
    assert active["preferences"] == settings
    cancelled = (await turn(client, path, headers, active, text_input("cancel", active)))["session"]
    restarted = (await turn(client, path, headers, cancelled, text_input("send email")))["session"]
    assert restarted["task"]["task_id"] != active["task"]["task_id"]
    assert restarted["preferences"] == settings
    retry = await client.put(f"{path}/preferences", headers=headers, json=write)
    assert retry.json() == applied.json()
    assert (await client.get(f"{path}/preferences", headers=headers)).json() == {
        "state_version": 4,
        "preferences": settings,
    }
    assert (await client.get(other_path, headers=other_headers)).json() == other
    assert (await client.delete(path, headers=headers)).status_code == 204
    assert (await client.get(path, headers=headers)).json() == denied.json()
    assert (await new_session(client))[2]["preferences"] == original["preferences"]


@pytest.mark.asyncio
async def test_gmail_reports_review_recovery_and_completion(client):
    path, headers, state = await new_session(client)
    result = await turn(client, path, headers, state, text_input("send email"))
    assert result["route"] == "start_task"
    state = result["session"]
    assert state["task"]["progress"] == {"current_step": 1, "completed_steps": 0, "total_steps": 8}

    for step in (
        "open_gmail",
        "compose_email",
        "enter_recipient",
        "enter_subject",
        "enter_message",
    ):
        assert state["task"]["current_step_id"] == step
        state = (await turn(client, path, headers, state, text_input("yes", state)))["session"]
    assert state["task"]["current_step_id"] == "review_details"
    assert state["task"]["progress"]["completed_steps"] == 5
    assert "recipient_incorrect_reported" in state["task"]["recovery_trigger_ids"]
    for reply in ("no", "I'm not sure", "How do I do this?"):
        state = (await turn(client, path, headers, state, text_input(reply, state)))["session"]
        assert state["task"]["current_step_id"] == "review_details"
    wrong = report_input(state, "outcome_reported", "send_action_reported")
    state = (await turn(client, path, headers, state, wrong))["session"]
    assert state["task"]["verification"]["status"] == "insufficient"
    recovery = report_input(state, "recovery_trigger_reported", "recipient_incorrect_reported")
    state = (await turn(client, path, headers, state, recovery))["session"]
    assert state["task"]["current_step_id"] == "enter_recipient"
    assert state["task"]["progress"]["completed_steps"] == 2

    for step in (
        "enter_recipient",
        "enter_subject",
        "enter_message",
        "review_details",
        "send_email",
        "confirm_sent_notification",
    ):
        assert state["task"]["current_step_id"] == step
        expected = state["task"]["expected_response_id"]
        state = (
            await turn(
                client, path, headers, state, report_input(state, "outcome_reported", expected)
            )
        )["session"]
    assert state["task"]["state"] == "completed"
    assert state["task"]["progress"] == {"current_step": 8, "completed_steps": 8, "total_steps": 8}
    assert state["task"]["verification"]["provenance"] == "user_reported"
    assert state["task"]["expected_response_id"] is None
    assert state["task"]["available_actions"] == []
    blocked = await client.post(
        f"{path}/interactions",
        headers=headers,
        json=mutation(
            state, input=report_input(state, "outcome_reported", "sent_confirmation_reported")
        ),
    )
    assert blocked.status_code == 409
    assert (await client.get(path, headers=headers)).json() == state


@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("goal", "report_step", "trigger", "recover_to"),
    [
        ("send email", "enter_recipient", "recipient_unclear_or_wrong_reported", "enter_recipient"),
        ("send email", "review_details", "recipient_incorrect_reported", "enter_recipient"),
        ("send email", "review_details", "subject_incorrect_reported", "enter_subject"),
        ("send email", "review_details", "message_incorrect_reported", "enter_message"),
        (
            "send email",
            "confirm_sent_notification",
            "send_result_unclear_reported",
            "confirm_sent_notification",
        ),
        (
            "bus route to Pune",
            "search_destination",
            "destination_not_found_reported",
            "search_destination",
        ),
        (
            "bus route to Pune",
            "select_destination",
            "wrong_destination_reported",
            "search_destination",
        ),
        ("bus route to Pune", "enter_origin", "origin_incorrect_reported", "enter_origin"),
        ("bus route to Pune", "choose_public_transport", "no_routes_reported", "enter_origin"),
    ],
)
async def test_supported_recoveries_use_current_reported_evidence(
    client, goal, report_step, trigger, recover_to
):
    path, headers, state = await new_session(client)
    state = (await turn(client, path, headers, state, text_input(goal)))["session"]
    for _ in range(8):
        if state["task"]["current_step_id"] == report_step:
            break
        state = (await turn(client, path, headers, state, text_input("yes", state)))["session"]
    assert state["task"]["current_step_id"] == report_step
    assert trigger in state["task"]["recovery_trigger_ids"]
    recovered = (
        await turn(
            client, path, headers, state, report_input(state, "recovery_trigger_reported", trigger)
        )
    )["session"]
    assert recovered["task"]["current_step_id"] == recover_to
    assert recovered["task"]["verification"] == {
        "status": "failed",
        "provenance": "user_reported",
        "matched_trigger_id": trigger,
    }


@pytest.mark.asyncio
async def test_maps_clarification_controls_concurrency_and_completion(client):
    path, headers, state = await new_session(client)
    result = await turn(client, path, headers, state, text_input("do my taxes"))
    assert result["route"] == "unsupported"
    result = await turn(
        client, path, headers, result["session"], text_input("bus route and send email")
    )
    assert result["session"]["pending_question"]["kind"] == "goal_ambiguity"
    result = await turn(client, path, headers, result["session"], text_input("bus route"))
    assert result["session"]["pending_question"]["identifier"] == "destination"
    result = await turn(client, path, headers, result["session"], text_input("Pune or Mumbai"))
    assert result["session"]["task"] is None
    assert result["session"]["pending_question"]["identifier"] == "destination"
    result = await turn(client, path, headers, result["session"], text_input("Example Station"))
    assert "Example Station" not in json.dumps(result)
    state = result["session"]
    for control in ("repeat", "help", "pause", "resume"):
        result = await turn(client, path, headers, state, text_input(control, state))
        assert result["route"] == "task_control"
        state = result["session"]
        assert state["task"]["current_step_id"] == "open_maps"
        if control == "pause":
            assert state["task"]["confirmation_prompt"] is None
            assert state["task"]["available_actions"] == ["resume", "cancel"]
    assert state["task"]["state"] == "active"

    url = f"{path}/interactions"
    first = mutation(state, input=text_input("yes", state))
    competing = mutation(state, input=text_input("yes", state))
    outcomes = await asyncio.gather(
        client.post(url, headers=headers, json=first),
        client.post(url, headers=headers, json=first),
        client.post(url, headers=headers, json=competing),
    )
    assert [response.status_code for response in outcomes].count(200) == 2
    assert outcomes[0].json() == outcomes[1].json()
    assert outcomes[2].status_code == 409
    assert outcomes[2].json() == {
        "code": "stale_state",
        "message": "Refresh the session before sending another interaction.",
        "current_state_version": state["state_version"] + 1,
    }
    state = outcomes[0].json()["session"]
    assert state["task"]["current_step_id"] == "search_destination"
    mismatch = await client.post(url, headers=headers, json=mutation(state, input=first["input"]))
    assert mismatch.status_code == 409
    for step in (
        "search_destination",
        "select_destination",
        "open_directions",
        "enter_origin",
        "choose_public_transport",
    ):
        assert state["task"]["current_step_id"] == step
        result = await turn(client, path, headers, state, text_input("yes", state))
        state = result["session"]
    assert state["task"]["state"] == "completed"
    assert state["task"]["verification"]["provenance"] == "user_reported"
    assert (await client.get(path, headers=headers)).json() == state


@pytest.mark.asyncio
async def test_business_errors_are_bounded_and_do_not_echo_payloads(client, capsys):
    path, headers, state = await new_session(client)
    url = f"{path}/interactions"
    canary = "synthetic-private-input-canary"
    malformed = await client.post(
        url, headers=headers, json=mutation(state, input={**text_input(canary), "unknown": canary})
    )
    assert malformed.status_code == 422
    assert malformed.json()["code"] == "invalid_request"
    assert canary not in malformed.text
    assert malformed.headers["cache-control"] == "no-store"
    bad_id = mutation(state, input=text_input(canary))
    bad_id["interaction_id"] = canary
    assert (await client.post(url, headers=headers, json=bad_id)).status_code == 422
    assert (await client.post(url, headers=headers, content=canary)).status_code == 415

    async def oversized_body():
        for _ in range(3):
            yield b" " * 4096

    response = await client.post(
        url, headers={**headers, "Content-Type": "application/json"}, content=oversized_body()
    )
    assert response.status_code == 413
    assert (await client.get(path, headers=headers)).json() == state
    assert canary not in capsys.readouterr().out


@pytest.mark.asyncio
async def test_projection_failure_is_private_and_leaves_replay_available(
    client, monkeypatch, caplog
):
    path, headers, state = await new_session(client)
    url = f"{path}/interactions"
    payload = mutation(state, input=text_input("send email"))
    canary = "synthetic-collaborator-error-canary"

    def fail(_interaction_id, _result):
        raise RuntimeError(canary)

    with monkeypatch.context() as context:
        context.setattr("vazhi.api.v1.interactions.interaction_view", fail)
        failed = await client.post(url, headers=headers, json=payload)
    assert failed.status_code == 500
    assert failed.json()["code"] == "internal_error"
    assert failed.headers["cache-control"] == "no-store"
    assert (await client.get(path, headers=headers)).json() == state
    succeeded = await client.post(url, headers=headers, json=payload)
    assert succeeded.status_code == 200
    assert succeeded.json()["session"]["state_version"] == 1
    logs = caplog.text
    assert "session_request_failed" in logs
    assert canary not in failed.text
    assert canary not in logs
    assert headers["Authorization"] not in logs


@pytest.mark.asyncio
async def test_pause_guards_confirmations_and_uncertainty_never_advances(client):
    path, headers, start = await new_session(client)
    state = (await turn(client, path, headers, start, text_input("send email")))["session"]
    paused = (await turn(client, path, headers, state, text_input("pause", state)))["session"]
    assert paused["task"]["progress"] == state["task"]["progress"]
    blocked = await client.post(
        f"{path}/interactions",
        headers=headers,
        json=mutation(
            paused, input=report_input(paused, "outcome_reported", "gmail_open_reported")
        ),
    )
    assert blocked.status_code == 409
    invalid_control = await client.post(
        f"{path}/interactions",
        headers=headers,
        json=mutation(paused, input=text_input("repeat", paused)),
    )
    assert invalid_control.status_code == 409
    resumed = (await turn(client, path, headers, paused, text_input("resume", paused)))["session"]
    uncertain = report_input(resumed, "uncertain")
    invalid = await client.post(
        f"{path}/interactions",
        headers=headers,
        json=mutation(resumed, input={**uncertain, "identifier": "gmail_open_reported"}),
    )
    assert invalid.status_code == 422
    state = (await turn(client, path, headers, resumed, uncertain))["session"]
    assert state["task"]["current_step_id"] == "open_gmail"
    assert state["task"]["verification"]["status"] == "uncertain"
    assert state["task"]["instruction"] == resumed["task"]["instruction"]
    prefs = {**state["preferences"], "language": "ta-IN"}
    response = await client.put(
        f"{path}/preferences", headers=headers, json=mutation(state, preferences=prefs)
    )
    assert response.status_code == 200
    state["state_version"] = response.json()["state_version"]
    for control in ("repeat", "help", "pause", "resume"):
        state = (await turn(client, path, headers, state, text_input(control, state)))["session"]
        assert state["task"]["current_step_id"] == "open_gmail"
        assert state["task"]["instruction"]["language"] == "ta-IN"
    advanced = (await turn(client, path, headers, state, text_input("Done", state)))["session"]
    cancelled = (await turn(client, path, headers, advanced, text_input("cancel", advanced)))[
        "session"
    ]
    assert cancelled["task"]["state"] == "cancelled"
    assert cancelled["task"]["progress"] == {
        "current_step": 2,
        "completed_steps": 1,
        "total_steps": 8,
    }


@pytest.mark.asyncio
async def test_sessions_disappear_after_lifespan_restart_and_capacity_is_reported():
    app = create_app(Settings(session_max_active=1))
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        assert (await client.post(SESSIONS, json={})).status_code == 503
        async with app.router.lifespan_context(app):
            path, headers, _ = await new_session(client)
            response = await client.post(SESSIONS, json={})
            assert response.status_code == 503
            assert response.json()["code"] == "session_capacity_reached"
        async with app.router.lifespan_context(app):
            assert (await client.get(path, headers=headers)).status_code == 404
            await new_session(client)


@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("goal", "steps", "field"),
    [
        ("send email", 2, "recipient"),
        ("bus route to Pune", 1, "destination"),
    ],
)
async def test_real_dictation_cues_are_ordered_and_do_not_imply_evidence(
    client, goal, steps, field
):
    path, headers, initial = await new_session(client)
    state = (await turn(client, path, headers, initial, text_input(goal)))["session"]
    assert state["task"]["dictation_cues"] == []
    for _ in range(steps):
        state = (await turn(client, path, headers, state, text_input("yes", state)))["session"]
    assert [cue["text"].split()[0] for cue in state["task"]["dictation_cues"]] == [
        "Select",
        "Start",
        "Dictate",
        "Review",
        "Correct",
    ]
    assert all(
        field in cue["text"] and cue["language"] == "en-IN"
        for cue in state["task"]["dictation_cues"]
    )
    assert (await client.get(path, headers=headers)).json() == state
    paused = (await turn(client, path, headers, state, text_input("pause", state)))["session"]
    assert paused["task"]["dictation_cues"] == []
    prefs = {**paused["preferences"], "language": "hi-IN"}
    response = await client.put(
        f"{path}/preferences", headers=headers, json=mutation(paused, preferences=prefs)
    )
    assert response.status_code == 200
    paused["state_version"] = response.json()["state_version"]
    resumed = (await turn(client, path, headers, paused, text_input("resume", paused)))["session"]
    assert len(resumed["task"]["dictation_cues"]) == 5
    assert all(cue["language"] == "hi-IN" for cue in resumed["task"]["dictation_cues"])
    assert resumed["task"]["current_step_id"] == state["task"]["current_step_id"]


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "phrase", ["Done.", "I did it", "முடிச்சிட்டேன்", "Mudichiten", "हो गया", "Ho gaya"]
)
async def test_contextual_completion_commands_are_projected_and_advance_once(client, phrase):
    path, headers, initial = await new_session(client)
    state = (await turn(client, path, headers, initial, text_input("send email")))["session"]
    assert phrase.rstrip(".").lower() in state["task"]["voice_commands"]
    body = mutation(state, input=text_input(phrase, state))
    result = await client.post(f"{path}/interactions", headers=headers, json=body)
    assert result.json()["session"]["task"]["current_step_id"] == "compose_email"
    assert result.json()["session"]["task"]["verification"]["provenance"] == "user_reported"
    retry = await client.post(f"{path}/interactions", headers=headers, json=body)
    assert retry.json() == result.json()


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "phrase",
    [
        "What is the next step?",
        "I haven't done it",
        '"Done"',
        "＂Done＂",
        "I think it is done",
        "Next step",
    ],
)
async def test_unsafe_or_informational_confirmation_keeps_step(client, phrase):
    path, headers, initial = await new_session(client)
    state = (await turn(client, path, headers, initial, text_input("send email")))["session"]
    result = await turn(client, path, headers, state, text_input(phrase, state))
    assert result["session"]["task"]["current_step_id"] == "open_gmail"
