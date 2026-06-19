# Crowdjump app image — the FastAPI backend and the aiogram bot share it
# (different commands; see docker-compose.yml). Part of standing up the
# co-located self-hosted Telegram gateway deployment (routes R1 + R5 of
# devdocs/inquiries/2026-06-18_12-49__telegram-bot-architecture/finding.md).

FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# System deps: curl, used by the backend container's healthcheck (hits /health).
RUN apt-get update && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/*

# Dependencies first (layer-cached independently of the source).
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Application source + migration config.
COPY src ./src
COPY alembic.ini ./

# The app is imported top-level from src/ (app, config, bot.*, routers.*, ...),
# exactly as `make run` / `make bot` do (cd src && ...).
WORKDIR /app/src

EXPOSE 8000

# Default = the backend API. The bot service overrides this command in compose.
CMD ["python", "-m", "uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
