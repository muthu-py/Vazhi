"""Transport safeguards and dependencies shared by the Session routes."""

import re
from collections.abc import Callable, Coroutine, Mapping
from dataclasses import dataclass, field
from typing import Annotated, Any

import structlog
from fastapi import Depends, HTTPException, Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.routing import APIRoute
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from starlette.datastructures import MutableHeaders
from starlette.requests import ClientDisconnect
from starlette.types import ASGIApp, Message, Receive, Scope, Send

from vazhi.api.v1.schemas.session import ErrorResponse, SessionId
from vazhi.modules.user_preferences.public import PreferenceValidationError
from vazhi.session.public import InteractionService, SessionError, SessionErrorCode, SessionService

_LOG = structlog.get_logger("vazhi.session.http")
_BEARER = HTTPBearer(scheme_name="SessionBearer", auto_error=False)
_MAX_BODY_BYTES = 8192

_SESSION_ERRORS = {
    SessionErrorCode.SESSION_UNAVAILABLE: (
        404,
        "This session is unavailable. Start a new session.",
    ),
    SessionErrorCode.SESSION_CAPACITY: (503, "No session slots are available. Try again later."),
    SessionErrorCode.MUTATION_LIMIT: (
        409,
        "This session has reached its interaction limit. Start a new session.",
    ),
    SessionErrorCode.INTERACTION_CONFLICT: (
        409,
        "This interaction ID belongs to a different request.",
    ),
    SessionErrorCode.INVALID_INTERACTION: (422, "Submit a valid interaction."),
    SessionErrorCode.STALE_STATE: (409, "Refresh the session before sending another interaction."),
    SessionErrorCode.INVALID_TASK_CONTEXT: (
        409,
        "Refresh the session and act on the current step.",
    ),
}


def error_responses(*codes: int) -> dict[int | str, dict[str, Any]]:
    return {code: {"model": ErrorResponse} for code in codes}


class _RequestError(HTTPException):
    def __init__(
        self, status_code: int, code: str, message: str, headers: dict[str, str] | None = None
    ) -> None:
        self.code = code
        super().__init__(status_code, detail=message, headers=headers)


class SessionRoute(APIRoute):
    def get_route_handler(self) -> Callable[[Request], Coroutine[Any, Any, Response]]:
        endpoint = super().get_route_handler()

        async def handle(request: Request) -> Response:
            try:
                if request.method in {"POST", "PUT"}:
                    request = await _bounded_request(request)
                response = await endpoint(request)
            except _RequestError as exc:
                response = _error(exc.status_code, exc.code, exc.detail, headers=exc.headers)
            except SessionError as exc:
                status, message = _SESSION_ERRORS[exc.code]
                response = _error(status, exc.code.value, message, exc.current_state_version)
            except PreferenceValidationError:
                response = _error(422, "invalid_preferences", "Choose supported preference values.")
            except (RequestValidationError, ClientDisconnect):
                response = _error(422, "invalid_request", "Submit a valid session request.")
            except HTTPException as exc:
                response = (
                    _error(422, "invalid_request", "Submit a valid session request.")
                    if exc.status_code == 400
                    else _internal_error()
                )
            except Exception:
                response = _internal_error()
            return response

        return handle


class SessionNoStore:
    """Keep cache policy consistent for routed responses, redirects and errors."""

    def __init__(self, app: ASGIApp, path_prefix: str) -> None:
        self._app = app
        self._path_prefix = path_prefix

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self._app(scope, receive, send)
            return
        path = scope["path"]
        if path != self._path_prefix and not path.startswith(self._path_prefix + "/"):
            await self._app(scope, receive, send)
            return

        async def send_without_cache(message: Message) -> None:
            if message["type"] == "http.response.start":
                MutableHeaders(scope=message)["Cache-Control"] = "no-store"
            await send(message)

        await self._app(scope, receive, send_without_cache)


async def _bounded_request(request: Request) -> Request:
    media_type = request.headers.get("content-type", "").split(";", 1)[0].strip().lower()
    if (
        media_type != "application/json"
        or request.headers.get("content-encoding", "identity").lower() != "identity"
    ):
        raise _RequestError(415, "unsupported_media_type", "Send an uncompressed JSON request.")
    body = bytearray()
    async for chunk in request.stream():
        if len(body) + len(chunk) > _MAX_BODY_BYTES:
            raise _RequestError(413, "request_too_large", "The request body exceeds 8 KiB.")
        body.extend(chunk)

    async def receive() -> Message:
        return {"type": "http.request", "body": bytes(body), "more_body": False}

    return Request(request.scope, receive=receive)


def _error(
    status: int,
    code: str,
    message: str,
    version: int | None = None,
    headers: Mapping[str, str] | None = None,
) -> JSONResponse:
    error = ErrorResponse(code=code, message=message, current_state_version=version)
    return JSONResponse(error.model_dump(exclude_none=True), status_code=status, headers=headers)


def _internal_error() -> JSONResponse:
    _LOG.error("session_request_failed")
    return _error(500, "internal_error", "The request could not be completed.")


@dataclass(frozen=True, slots=True)
class SessionAccess:
    session_id: str
    access_token: str = field(repr=False)


async def require_access(
    session_id: SessionId,
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(_BEARER)],
) -> SessionAccess:
    if credentials is None or not re.fullmatch(r"[A-Za-z0-9_-]{43}", credentials.credentials):
        raise _RequestError(
            401,
            "invalid_session_credentials",
            "Supply the session bearer credential.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return SessionAccess(session_id, credentials.credentials)


@dataclass(frozen=True, slots=True)
class SessionAPI:
    sessions: SessionService
    interactions: InteractionService


async def require_session_api(request: Request) -> SessionAPI:
    services = getattr(request.app.state, "session_api", None)
    if not request.app.state.ready or not isinstance(services, SessionAPI):
        raise _RequestError(503, "not_ready", "The session service is not ready.")
    return services


Access = Annotated[SessionAccess, Depends(require_access)]
Services = Annotated[SessionAPI, Depends(require_session_api)]
