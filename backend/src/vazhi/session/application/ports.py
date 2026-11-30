"""Storage and consistency contract for Session."""

from collections.abc import Callable
from dataclasses import dataclass, field
from enum import StrEnum
from typing import Protocol

from vazhi.modules.user_preferences.public import UserPreferences
from vazhi.session.domain.session_snapshot import CreatedSession, MutationResult, SessionSnapshot


class SessionErrorCode(StrEnum):
    SESSION_UNAVAILABLE = "session_unavailable"
    SESSION_CAPACITY = "session_capacity_reached"
    MUTATION_LIMIT = "session_mutation_limit"
    INTERACTION_CONFLICT = "interaction_conflict"
    INVALID_INTERACTION = "invalid_interaction"
    STALE_STATE = "stale_state"
    INVALID_TASK_CONTEXT = "invalid_task_context"


class SessionError(Exception):
    def __init__(self, code: SessionErrorCode, current_state_version: int | None = None) -> None:
        self.code = code
        self.current_state_version = current_state_version
        super().__init__(code.value)


@dataclass(frozen=True, slots=True)
class MutationKey:
    interaction_id: str
    expected_state_version: int
    fingerprint: bytes = field(repr=False)


class SessionRepository(Protocol):
    def create(self, preferences: UserPreferences) -> CreatedSession: ...

    async def read(self, session_id: str, access_token: str) -> SessionSnapshot: ...

    async def terminate(self, session_id: str, access_token: str) -> None: ...

    async def mutate(
        self,
        session_id: str,
        access_token: str,
        key: MutationKey,
        prepare: Callable[[SessionSnapshot], MutationResult],
    ) -> MutationResult: ...
