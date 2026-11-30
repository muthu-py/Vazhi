"""Composition root for the ASGI application."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

import structlog
from fastapi import FastAPI

from vazhi.api.v1.technical import router
from vazhi.core.config.settings import Settings
from vazhi.core.logging.configuration import configure_logging
from vazhi.modules.workflow_definition.public import load_workflow_catalogue

logger = structlog.get_logger("vazhi.bootstrap")


def create_app(settings: Settings | None = None) -> FastAPI:
    config = settings if settings is not None else Settings()
    docs_enabled = config.environment == "development"

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        app.state.workflow_catalogue = load_workflow_catalogue()
        configure_logging(config.log_level)
        logger.info("application_started", environment=config.environment, version=config.version)
        app.state.ready = True
        try:
            yield
        finally:
            app.state.ready = False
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
    app.include_router(router, prefix=config.api_prefix)
    return app
