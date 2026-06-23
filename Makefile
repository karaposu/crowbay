VENV := .venv/bin
M ?= update

run:
	cd src && ../$(VENV)/python -m uvicorn app:app --reload --port 8000

bot:
	cd src && ../$(VENV)/python -m bot.main

bot-logout:         # one-time: log the bot out of the cloud so it can use the gateway (R2)
	cd src && ../$(VENV)/python -m bot.logout_cloud

test:
	$(VENV)/pytest

migrate:
	$(VENV)/alembic upgrade head

makemigration:
	$(VENV)/alembic revision --autogenerate -m "$(M)"

seed:
	cd src && ../$(VENV)/python -m db.seed

seed-admin:
	cd src && ../$(VENV)/python -m db.seed_admin

lint:
	$(VENV)/ruff check src && $(VENV)/ruff format --check src

format:
	$(VENV)/ruff format src && $(VENV)/ruff check --fix src

# --- docker-compose: the co-located self-hosted Telegram gateway (R1+R5) ---
gateway:            # just the gateway, in the background
	docker compose up -d telegram-bot-api

up:                 # gateway + backend (the co-located pair)
	docker compose up --build

up-bot:             # gateway + backend + bot
	docker compose --profile bot up --build

down:
	docker compose down

.PHONY: run bot bot-logout test migrate makemigration seed seed-admin lint format gateway up up-bot down
