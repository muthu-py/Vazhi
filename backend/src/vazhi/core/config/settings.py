"""Environment configuration shared by the app and container probe."""

from importlib.metadata import version
from typing import Annotated, Literal

from pydantic import Field, StringConstraints
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="VAZHI_")

    app_name: str = "Vazhi"
    environment: Literal["development", "production"] = "development"
    version: str = version("vazhi-backend")
    debug: bool = False
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"
    api_prefix: Annotated[str, StringConstraints(pattern=r"^/api/v[1-9][0-9]*$")] = "/api/v1"
    session_idle_timeout_seconds: Annotated[int, Field(ge=1, le=86400)] = 1800
    session_sweep_interval_seconds: Annotated[int, Field(ge=1, le=300)] = 30
    session_max_active: Annotated[int, Field(ge=1, le=256)] = 128
    session_max_mutations: Annotated[int, Field(ge=1, le=512)] = 256
