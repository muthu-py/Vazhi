"""Create, retrieve and terminate a session."""

from fastapi import APIRouter, Request, Response

from vazhi.api.v1.schemas.session import (
    CreatedSessionResponse,
    CreateSessionBody,
    SessionResponse,
    session_view,
)
from vazhi.api.v1.session_http import Access, Services, SessionRoute, error_responses

router = APIRouter(prefix="/sessions", tags=["Sessions"], route_class=SessionRoute)


@router.post(
    "",
    status_code=201,
    responses=error_responses(413, 415, 422, 500, 503),
)
async def create_session(
    _body: CreateSessionBody, request: Request, response: Response, services: Services
) -> CreatedSessionResponse:
    created = services.sessions.create()
    location = request.url_for("get_session", session_id=created.snapshot.session_id)
    response.headers["Location"] = location.path
    return CreatedSessionResponse(
        access_token=created.access_token, session=session_view(created.snapshot)
    )


@router.get("/{session_id}", responses=error_responses(401, 404, 422, 500, 503))
async def get_session(access: Access, services: Services) -> SessionResponse:
    snapshot = await services.sessions.read(access.session_id, access.access_token)
    return session_view(snapshot)


@router.delete("/{session_id}", status_code=204, responses=error_responses(401, 404, 422, 500, 503))
async def terminate_session(access: Access, services: Services) -> Response:
    await services.sessions.terminate(access.session_id, access.access_token)
    return Response(status_code=204)
