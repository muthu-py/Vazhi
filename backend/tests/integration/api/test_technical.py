import json
from pathlib import Path

import pytest
from httpx import ASGITransport, AsyncClient
from pytest import CaptureFixture, MonkeyPatch

from vazhi.bootstrap.application import create_app
from vazhi.core.config.settings import Settings
from vazhi.modules.workflow_definition.public import WorkflowDefinitionError


def test_default_settings(tmp_path: Path, monkeypatch: MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    for field in Settings.model_fields:
        monkeypatch.delenv(f"VAZHI_{field.upper()}", raising=False)

    settings = Settings()
    assert settings.app_name == "Vazhi"
    assert settings.api_prefix == "/api/v1"
    assert settings.environment == "development"
    assert settings.debug is False
    assert not (tmp_path / ".env").exists()


@pytest.mark.asyncio
async def test_health_and_readiness_during_lifespan(capsys: CaptureFixture[str]) -> None:
    app = create_app()
    async with (
        app.router.lifespan_context(app),
        AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client,
    ):
        health = await client.get("/api/v1/health")
        readiness = await client.get("/api/v1/ready")
        assert (health.status_code, health.json()) == (200, {"status": "ok"})
        assert (readiness.status_code, readiness.json()) == (200, {"status": "ready"})
        assert health.headers["cache-control"] == "no-store"
        assert readiness.headers["cache-control"] == "no-store"
        assert [
            workflow.workflow_id
            for workflow in app.state.workflow_catalogue.list_supported_workflows()
        ] == ["gmail.send_email", "maps.public_transport"]

    events = [json.loads(line) for line in capsys.readouterr().out.splitlines()]
    assert [event["event"] for event in events] == ["application_started", "application_stopped"]
    assert all(event["level"] == "info" for event in events)


@pytest.mark.asyncio
async def test_invalid_workflow_catalogue_prevents_startup(monkeypatch: MonkeyPatch) -> None:
    def fail_to_load_catalogue() -> None:
        raise WorkflowDefinitionError("invalid packaged workflow")

    monkeypatch.setattr(
        "vazhi.bootstrap.application.load_workflow_catalogue", fail_to_load_catalogue
    )
    app = create_app()

    with pytest.raises(WorkflowDefinitionError, match="invalid packaged workflow"):
        async with app.router.lifespan_context(app):
            pytest.fail("Application should not start with invalid workflow definitions")

    assert app.state.ready is False


@pytest.mark.asyncio
async def test_readiness_tracks_lifespan() -> None:
    app = create_app()
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        assert (await client.get("/api/v1/health")).status_code == 200
        response = await client.get("/api/v1/ready")
        assert (response.status_code, response.json()) == (503, {"status": "not_ready"})
        async with app.router.lifespan_context(app):
            assert (await client.get("/api/v1/ready")).status_code == 200
        assert (await client.get("/api/v1/ready")).status_code == 503


@pytest.mark.asyncio
async def test_openapi_exposes_only_technical_routes() -> None:
    app = create_app()
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        assert (await client.get("/api/docs")).status_code == 200
        schema = (await client.get("/api/openapi.json")).json()
        assert set(schema["paths"]) == {"/api/v1/health", "/api/v1/ready"}
        health = schema["components"]["schemas"]["HealthResponse"]["properties"]
        assert health["status"]["const"] == "ok"
        ready = schema["paths"]["/api/v1/ready"]["get"]["responses"]
        assert set(ready) == {"200", "503"}


@pytest.mark.asyncio
async def test_production_disables_docs_and_debug(
    monkeypatch: MonkeyPatch, capsys: CaptureFixture[str]
) -> None:
    monkeypatch.setenv("VAZHI_ENVIRONMENT", "production")
    monkeypatch.setenv("VAZHI_DEBUG", "true")
    monkeypatch.setenv("VAZHI_API_PREFIX", "/api/v2")
    monkeypatch.setenv("VAZHI_LOG_LEVEL", "WARNING")
    app = create_app()
    assert app.debug is False
    async with (
        app.router.lifespan_context(app),
        AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client,
    ):
        assert (await client.get("/api/docs")).status_code == 404
        assert (await client.get("/api/openapi.json")).status_code == 404
        assert (await client.get("/api/v2/ready")).status_code == 200
        assert (await client.get("/api/v1/ready")).status_code == 404
    assert capsys.readouterr().out == ""
