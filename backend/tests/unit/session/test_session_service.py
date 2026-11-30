import asyncio
from dataclasses import replace
from uuid import uuid4

import pytest

from vazhi.modules.user_preferences.public import default_preferences, validate_preferences
from vazhi.session.application.ports import SessionError
from vazhi.session.application.session_service import SessionService
from vazhi.session.infrastructure.in_memory_repository import InMemorySessionRepository


@pytest.fixture
def clock():
    time = [0.0]
    return time


@pytest.fixture
def store(clock):
    return InMemorySessionRepository(
        idle_timeout_seconds=10, max_sessions=2, max_mutations=2, clock=lambda: clock[0]
    )


@pytest.fixture
def service(store):
    return SessionService(store)


def preferences(speed: float = 0.9):
    return validate_preferences(
        language="ta-IN", speech_speed=speed, high_contrast=True, text_size_px=26
    )


@pytest.mark.asyncio
async def test_session_access_isolated_and_expired_entries_reaped(service, store, clock):
    first = service.create()
    second = service.create()
    assert first.snapshot.session_id != second.snapshot.session_id
    assert first.access_token != second.access_token
    assert len(first.snapshot.session_id) == 22
    assert len(first.access_token) == 43
    assert first.snapshot.preferences == default_preferences()
    with pytest.raises(SessionError, match="session_capacity_reached"):
        service.create()
    clock[0] = 8
    with pytest.raises(SessionError, match="session_unavailable"):
        await service.read(first.snapshot.session_id, second.access_token)
    await service.read(second.snapshot.session_id, second.access_token)
    clock[0] = 10
    assert store.reap_expired() == 1
    with pytest.raises(SessionError, match="session_unavailable"):
        await service.read(first.snapshot.session_id, first.access_token)
    service.create()
    await service.terminate(second.snapshot.session_id, second.access_token)
    with pytest.raises(SessionError, match="session_unavailable"):
        await service.read(second.snapshot.session_id, second.access_token)


@pytest.mark.asyncio
async def test_atomic_preference_replace_and_exact_replay(service, clock):
    created = service.create()
    identity = (created.snapshot.session_id, created.access_token)
    first_id = str(uuid4())
    second_id = str(uuid4())
    first = await service.replace_preferences(*identity, first_id, 0, preferences())
    second = await service.replace_preferences(*identity, second_id, 1, preferences(1.1))
    assert first.state_version == 1
    assert second.state_version == 2
    assert await service.replace_preferences(*identity, first_id, 0, preferences()) == first
    with pytest.raises(SessionError, match="interaction_conflict"):
        await service.replace_preferences(*identity, first_id, 0, preferences(1.0))
    with pytest.raises(SessionError, match="stale_state") as stale:
        await service.replace_preferences(*identity, str(uuid4()), 1, preferences())
    assert stale.value.current_state_version == 2
    with pytest.raises(SessionError, match="session_mutation_limit"):
        await service.replace_preferences(*identity, str(uuid4()), 2, preferences())
    assert (await service.read(*identity)).preferences == preferences(1.1)
    clock[0] = 9
    assert await service.replace_preferences(*identity, first_id, 0, preferences()) == first
    clock[0] = 10
    with pytest.raises(SessionError, match="session_unavailable"):
        await service.read(*identity)


@pytest.mark.asyncio
async def test_failed_preparation_does_not_commit_and_competing_writes_serialize(service):
    created = service.create()
    identity = (created.snapshot.session_id, created.access_token)
    first_id = str(uuid4())

    def fail(_snapshot):
        raise RuntimeError("injected projection failure")

    with pytest.raises(RuntimeError, match="projection failure"):
        await service.replace_preferences(*identity, first_id, 0, preferences(), fail)
    assert await service.read(*identity) == created.snapshot

    outcomes = await asyncio.gather(
        service.replace_preferences(*identity, first_id, 0, preferences()),
        service.replace_preferences(*identity, str(uuid4()), 0, preferences(1.0)),
        return_exceptions=True,
    )
    assert sum(isinstance(outcome, SessionError) for outcome in outcomes) == 1
    snapshot = await service.read(*identity)
    failures = [outcome for outcome in outcomes if isinstance(outcome, SessionError)]
    assert failures[0].code == "stale_state"
    successful = [outcome for outcome in outcomes if not isinstance(outcome, BaseException)]
    assert snapshot == successful[0]
    assert snapshot == replace(created.snapshot, state_version=1, preferences=snapshot.preferences)


@pytest.mark.asyncio
async def test_queued_requests_cannot_revive_expired_or_deleted_entry(service, store, clock):
    initial = service.create()
    session_id = initial.snapshot.session_id
    access = (session_id, initial.access_token)
    entry = store._entries[session_id]
    async with entry.lock:
        expired_reader = asyncio.create_task(service.read(*access))
        await asyncio.sleep(0)
        clock[0] = 10
        assert store.reap_expired() == 0
    with pytest.raises(SessionError, match="session_unavailable"):
        await expired_reader
    assert session_id not in store._entries

    initial = service.create()
    session_id = initial.snapshot.session_id
    access = (session_id, initial.access_token)
    async with store._entries[session_id].lock:
        termination = asyncio.create_task(service.terminate(*access))
        await asyncio.sleep(0)
        writer = asyncio.create_task(
            service.replace_preferences(*access, str(uuid4()), 0, preferences())
        )
        await asyncio.sleep(0)
    await termination
    with pytest.raises(SessionError, match="session_unavailable"):
        await writer
    assert session_id not in store._entries
