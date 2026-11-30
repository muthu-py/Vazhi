"""Composition root for the ASGI application."""

import asyncio
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager, suppress
from functools import partial

import structlog
from fastapi import FastAPI

from vazhi.api.v1 import interactions, preferences, sessions, technical
from vazhi.api.v1.session_http import SessionAPI, SessionNoStore
from vazhi.core.config.settings import Settings
from vazhi.core.logging.configuration import configure_logging
from vazhi.modules.conversation.public import ConversationService
from vazhi.modules.goal_understanding.public import resolve_goal_parameter, understand_goal
from vazhi.modules.task_orchestration.public import TaskOrchestrator
from vazhi.modules.workflow_definition.public import load_workflow_catalogue
from vazhi.session.infrastructure.in_memory_repository import InMemorySessionRepository
from vazhi.session.public import InteractionService, SessionService

logger = structlog.get_logger("vazhi.bootstrap")


def create_app(settings: Settings | None = None) -> FastAPI:
    config = settings if settings is not None else Settings()
    docs_enabled = config.environment == "development"

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        catalogue = load_workflow_catalogue()
        app.state.workflow_catalogue = catalogue
        repository = InMemorySessionRepository(
            idle_timeout_seconds=config.session_idle_timeout_seconds,
            max_sessions=config.session_max_active,
            max_mutations=config.session_max_mutations,
        )
        task_service = TaskOrchestrator(catalogue)
        conversation = ConversationService(
            partial(understand_goal, catalogue=catalogue),
            task_service,
            partial(resolve_goal_parameter, catalogue=catalogue),
        )
        session_service = SessionService(repository)
        app.state.session_api = SessionAPI(
            session_service, InteractionService(session_service, conversation, task_service)
        )
        configure_logging(config.log_level)
        logger.info("application_started", environment=config.environment, version=config.version)
        sweeper = asyncio.create_task(
            _sweep_sessions(repository, config.session_sweep_interval_seconds)
        )
        app.state.ready = True
        try:
            yield
        finally:
            app.state.ready = False
            app.state.session_api = None
            sweeper.cancel()
            with suppress(asyncio.CancelledError):
                await sweeper
            repository.clear()
            logger.info("application_stopped")

    app = FastAPI(
        title=config.app_name,
        version=config.version,
        debug=config.debug and docs_enabled,
        lifespan=lifespan,
        docs_url="/api/docs" if docs_enabled else None,
        openapi_url="/api/openapi.json" if docs_enabled else None,
        redoc_url=None,
        swagger_ui_oauth2_redirect_url=None,
    )
    app.state.ready = False
    app.add_middleware(SessionNoStore, path_prefix=f"{config.api_prefix}/sessions")
    for routes in (technical, sessions, interactions, preferences):
        app.include_router(routes.router, prefix=config.api_prefix)
    return app


async def _sweep_sessions(repository: InMemorySessionRepository, interval: int) -> None:
    while True:
        await asyncio.sleep(interval)
        repository.reap_expired()
