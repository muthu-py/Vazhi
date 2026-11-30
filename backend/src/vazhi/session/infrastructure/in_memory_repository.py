"""Process-local coordinated session storage for a single event loop."""

import asyncio
from collections.abc import AsyncIterator, Callable
from contextlib import asynccontextmanager
from dataclasses import dataclass, field, replace
from datetime import UTC, datetime
from hashlib import sha256
from hmac import compare_digest
from secrets import token_urlsafe
from time import monotonic

from vazhi.modules.user_preferences.public import UserPreferences
from vazhi.session.application.ports import MutationKey, SessionError, SessionErrorCode
from vazhi.session.domain.session_snapshot import CreatedSession, MutationResult, SessionSnapshot


@dataclass(frozen=True, slots=True)
class _Replay:
    fingerprint: bytes = field(repr=False)
    result: MutationResult


@dataclass(slots=True)
class _Entry:
    snapshot: SessionSnapshot
    token_digest: bytes = field(repr=False)
    deadline: float
    lock: asyncio.Lock = field(default_factory=asyncio.Lock)
    replays: dict[str, _Replay] = field(default_factory=dict, repr=False)


class InMemorySessionRepository:
    def __init__(
        self,
        *,
        idle_timeout_seconds: int,
        max_sessions: int,
        max_mutations: int,
        clock: Callable[[], float] = monotonic,
    ) -> None:
        self._timeout = idle_timeout_seconds
        self._max_sessions = max_sessions
        self._max_mutations = max_mutations
        self._clock = clock
        self._entries: dict[str, _Entry] = {}

    def create(self, preferences: UserPreferences) -> CreatedSession:
        self.reap_expired()
        if len(self._entries) >= self._max_sessions:
            raise SessionError(SessionErrorCode.SESSION_CAPACITY)
        session_id = token_urlsafe(16)
        while session_id in self._entries:
            session_id = token_urlsafe(16)
        token = token_urlsafe(32)
        snapshot = SessionSnapshot(session_id, datetime.now(UTC), self._timeout, preferences)
        self._entries[session_id] = _Entry(snapshot, _digest(token), self._clock() + self._timeout)
        return CreatedSession(snapshot, token)

    async def read(self, session_id: str, access_token: str) -> SessionSnapshot:
        async with self._access(session_id, access_token) as entry:
            entry.deadline = self._clock() + self._timeout
            return entry.snapshot

    async def terminate(self, session_id: str, access_token: str) -> None:
        async with self._access(session_id, access_token):
            del self._entries[session_id]

    async def mutate(
        self,
        session_id: str,
        access_token: str,
        key: MutationKey,
        prepare: Callable[[SessionSnapshot], MutationResult],
    ) -> MutationResult:
        async with self._access(session_id, access_token) as entry:
            replay = entry.replays.get(key.interaction_id)
            if replay is not None:
                if not compare_digest(replay.fingerprint, key.fingerprint):
                    raise SessionError(SessionErrorCode.INTERACTION_CONFLICT)
                return replay.result

            version = entry.snapshot.state_version
            if key.expected_state_version != version:
                raise SessionError(SessionErrorCode.STALE_STATE, version)
            if len(entry.replays) >= self._max_mutations:
                raise SessionError(SessionErrorCode.MUTATION_LIMIT)

            result = prepare(replace(entry.snapshot, state_version=version + 1))
            replay = _Replay(key.fingerprint, result)
            deadline = self._clock() + self._timeout
            # Commit without yielding or calling collaborators.
            entry.replays[key.interaction_id] = replay
            entry.snapshot = result.snapshot
            entry.deadline = deadline
            return result

    def reap_expired(self) -> int:
        now = self._clock()
        expired = [
            session_id
            for session_id, entry in self._entries.items()
            if not entry.lock.locked() and entry.deadline <= now
        ]
        for session_id in expired:
            del self._entries[session_id]
        return len(expired)

    def clear(self) -> None:
        self._entries.clear()

    @asynccontextmanager
    async def _access(self, session_id: str, access_token: str) -> AsyncIterator[_Entry]:
        entry = self._entries.get(session_id)
        digest = entry.token_digest if entry is not None else bytes(32)
        if not compare_digest(digest, _digest(access_token)) or entry is None:
            raise SessionError(SessionErrorCode.SESSION_UNAVAILABLE)
        async with entry.lock:
            if self._entries.get(session_id) is not entry:
                raise SessionError(SessionErrorCode.SESSION_UNAVAILABLE)
            if entry.deadline <= self._clock():
                del self._entries[session_id]
                raise SessionError(SessionErrorCode.SESSION_UNAVAILABLE)
            yield entry


def _digest(token: str) -> bytes:
    return sha256(token.encode("utf-8")).digest()
