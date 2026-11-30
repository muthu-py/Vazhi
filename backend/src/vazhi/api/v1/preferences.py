"""Read and replace preferences for an active session."""

from fastapi import APIRouter

from vazhi.api.v1.schemas.session import (
    PreferenceResponse,
    ReplacePreferencesBody,
    preference_view,
)
from vazhi.api.v1.session_http import Access, Services, SessionRoute, error_responses
from vazhi.session.public import SessionSnapshot

router = APIRouter(tags=["Preferences"], route_class=SessionRoute)


@router.get(
    "/sessions/{session_id}/preferences",
    responses=error_responses(401, 404, 422, 500, 503),
)
async def get_preferences(access: Access, services: Services) -> PreferenceResponse:
    snapshot = await services.sessions.read(access.session_id, access.access_token)
    return preference_view(snapshot)


@router.put(
    "/sessions/{session_id}/preferences",
    responses=error_responses(401, 404, 409, 413, 415, 422, 500, 503),
)
async def replace_preferences(
    body: ReplacePreferencesBody, access: Access, services: Services
) -> PreferenceResponse:
    def validate_projection(snapshot: SessionSnapshot) -> None:
        preference_view(snapshot)

    snapshot = await services.sessions.replace_preferences(
        access.session_id,
        access.access_token,
        body.interaction_id,
        body.expected_state_version,
        body.preferences.to_domain(),
        validate_projection,
    )
    return preference_view(snapshot)
