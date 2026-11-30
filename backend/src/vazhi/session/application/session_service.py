"""Coordinate access and preference changes with session-wide revisions."""

import hmac
import json
from collections.abc import Callable
from dataclasses import replace
from secrets import token_bytes
from uuid import UUID

from vazhi.modules.user_preferences.public import UserPreferences, default_preferences
from vazhi.session.application.ports import (
    MutationKey,
    SessionError,
    SessionErrorCode,
    SessionRepository,
)
from vazhi.session.domain.session_snapshot import CreatedSession, MutationResult, SessionSnapshot


class SessionService:
    def __init__(self, repository: SessionRepository) -> None:
        self._repository = repository
        self._fingerprint_key = token_bytes(32)

    def create(self) -> CreatedSession:
        return self._repository.create(default_preferences())

    async def read(self, session_id: str, access_token: str) -> SessionSnapshot:
        return await self._repository.read(session_id, access_token)

    async def terminate(self, session_id: str, access_token: str) -> None:
        await self._repository.terminate(session_id, access_token)

    async def replace_preferences(
        self,
        session_id: str,
        access_token: str,
        interaction_id: str,
        expected_state_version: int,
        preferences: UserPreferences,
        validate_projection: Callable[[SessionSnapshot], None] | None = None,
    ) -> SessionSnapshot:
        def prepare(snapshot: SessionSnapshot) -> MutationResult:
            updated = replace(snapshot, preferences=preferences)
            if validate_projection is not None:
                validate_projection(updated)
            return MutationResult(updated)

        result = await self.mutate(
            session_id,
            access_token,
            interaction_id,
            expected_state_version,
            (
                "PUT preferences",
                preferences.language,
                preferences.speech_speed,
                preferences.text_size_px,
                preferences.high_contrast,
            ),
            prepare,
        )
        return result.snapshot

    async def mutate(
        self,
        session_id: str,
        access_token: str,
        interaction_id: str,
        expected_state_version: int,
        fingerprint_fields: tuple[str | int | float | bool | None, ...],
        prepare: Callable[[SessionSnapshot], MutationResult],
    ) -> MutationResult:
        try:
            parsed = UUID(interaction_id)
        except ValueError as exc:
            raise SessionError(SessionErrorCode.INVALID_INTERACTION) from exc
        if (
            parsed.version != 4
            or str(parsed) != interaction_id
            or type(expected_state_version) is not int
            or expected_state_version < 0
        ):
            raise SessionError(SessionErrorCode.INVALID_INTERACTION)
        payload = json.dumps(
            (expected_state_version, *fingerprint_fields), separators=(",", ":"), allow_nan=False
        ).encode("ascii")
        fingerprint = hmac.digest(self._fingerprint_key, payload, "sha256")
        key = MutationKey(interaction_id, expected_state_version, fingerprint)
        return await self._repository.mutate(session_id, access_token, key, prepare)
