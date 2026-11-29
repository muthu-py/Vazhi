FROM ghcr.io/astral-sh/uv:0.13.10 AS uv
FROM python:3.12-slim AS builder

WORKDIR /app
ENV UV_LINK_MODE=copy
COPY --from=uv /uv /usr/local/bin/uv
COPY pyproject.toml uv.lock ./
RUN --mount=type=cache,target=/root/.cache/uv uv sync --locked --no-dev --no-install-project
COPY src ./src
RUN --mount=type=cache,target=/root/.cache/uv uv sync --locked --no-dev --no-editable

FROM python:3.12-slim
WORKDIR /app
ENV PATH="/app/.venv/bin:$PATH" \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    VAZHI_ENVIRONMENT=production
COPY --from=builder /app/.venv /app/.venv
USER 10001:10001
EXPOSE 8000
CMD ["uvicorn", "vazhi.main:app", "--host", "0.0.0.0", "--port", "8000", "--no-access-log"]
