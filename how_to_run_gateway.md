# Running the Self-Hosted Telegram Gateway (co-located deployment)

This stands up the **Local Bot API Server** as our self-hosted **Telegram
gateway**, co-located with the backend on a **shared file volume**. It is the
foundation step (routes **R1 + R5**) from
`devdocs/inquiries/2026-06-18_12-49__telegram-bot-architecture/finding.md`.

## What it does (and why)

The public Telegram Bot API caps a bot's file *download* at ~20MB, which would
drop large screen recordings. Self-hosting the Bot API server removes that cap
(up to ~2GB) **and** makes incoming files land on **our** infrastructure.

In `--local` mode the gateway saves each downloaded file to its own disk and
`getFile` returns a **local absolute path** (under `/var/lib/telegram-bot-api`)
instead of a URL. The trick that makes this useful: the **backend mounts the
same volume at the same path**, so it can read the file **directly from disk** —
no re-streaming gigabytes back through the bot.

```
        Telegram cloud
              |  (pushes the file)
              v
  +-----------------------------+   getFile -> /var/lib/telegram-bot-api/<token>/videos/file_7.mp4
  |  telegram-bot-api (gateway) | ------------------------------------------------------------+
  |  --local, ~2GB, internal    |                                                             |
  +--------------+--------------+                                                             |
                 | writes                                                                     | reads (same path)
                 v                                                                            v
   [ shared volume: tg-files @ /var/lib/telegram-bot-api ]  <-----------------------  +---------------+
                                                                                      |   backend     |
                                                                                      |  (FastAPI)    |
                                                                                      +---------------+
```

## Prerequisites

1. **Docker + Docker Compose** (Docker Desktop, or engine + compose v2).
2. A Telegram **`api_id` + `api_hash`** — get them at <https://my.telegram.org>
   → *API development tools*. (These identify the *app*; they are different from
   the bot's `BOT_TOKEN`.)
3. Fill `.env` (copy from `.env.example`):
   - `TELEGRAM_API_ID`, `TELEGRAM_API_HASH` — for the gateway.
   - `SECRET_KEY`, `BOT_BRIDGE_SECRET`, `BOT_TOKEN` — as before.

## Run it

```bash
# gateway + backend (the co-located pair)
docker compose up --build           # or: make up

# ONE-TIME: log the bot out of Telegram's cloud so it can use the local gateway
# (do this once after setting BOT_TOKEN in .env; see "Routing the bot" below)
make bot-logout

# add the bot too (it talks to the backend, and Telegram via the gateway)
docker compose --profile bot up --build   # or: make up-bot

# just the gateway, in the background
make gateway                        # = docker compose up -d telegram-bot-api
```

### Routing the bot through the gateway (R2)

The bot's aiogram session is pointed at the gateway whenever `TELEGRAM_API_BASE`
is set — only the base URL changes; every handler is identical (the
pure-API-client invariant). In compose the bot service sets it automatically
(`http://telegram-bot-api:8081`); for a host-run bot (`make bot`) set it in `.env`.

**One-time logout.** Telegram requires a bot to log out of its *cloud* Bot API
server before it can run against a self-hosted one. Run `make bot-logout` once
after setting `BOT_TOKEN`. (You then cannot log back into the cloud for ~10 min.)
Skip it on a token that has never run on the cloud.

The backend is published on **http://localhost:8000**; the **gateway is NOT
published** — it stays on the internal Docker network (`crowdjump`), reachable
inside compose as `http://telegram-bot-api:8081`. The web client (`fe/`) is
unchanged: `cd fe && python3 -m http.server 5173`.

### Database

The backend container bind-mounts `./src`, so it uses the **same SQLite DB as
your host**. Migrate once on the host:

```bash
make migrate seed
```

(Postgres is the storage target per the proof-capture finding; swapping
`DATABASE_URL` is a separate step, out of scope for R1 + R5.)

## Scope: what this is, and what comes next

This delivers **R1** (the gateway), **R5** (co-location + the shared volume), and
**R2** (the bot routed through the gateway — `bot/main.py` points its aiogram
session at `TELEGRAM_API_BASE` when set; identical handler code, only the base
URL changes). It deliberately does **not**:

- **Build the file-ingest path (R4).** The backend can *reach* the shared dir
  (`TG_BOT_API_FILE_DIR=/var/lib/telegram-bot-api`, read-only), but the
  submit-handler → reference → backend-reads-bytes → bytea flow is route R4.
- **Raise the file cap (R3).** Now that R2 routes the bot through the gateway,
  the ~20MB cap is liftable — raise `TG_FILE_LIMIT_MB` once the gateway path is
  confirmed end-to-end. It stays 20 until then.

The gateway's scope is **Telegram I/O only** (messages + files) — it does **not**
carry the TON rail's crypto sends (a different rail entirely).

## Operational notes

- **Secrets** live only in `.env` (gitignored); the compose file references
  them — nothing is hardcoded.
- **Internal network.** The gateway has no published host port by design. To run
  the bot on the *host* (`make bot`) against the compose gateway, publish `8081`
  temporarily (add a `ports:` mapping) — but the default is the secure
  internal-only setup with the bot in compose.
- **Availability.** A `restart: unless-stopped` policy is set. The full
  single-point-of-failure posture — a healthcheck, monitoring, and the HA
  decision — is route **R8** (the gateway is a SPOF for the whole Telegram
  surface: if it is down, the bot can neither receive nor send).
- **Staging cleanup.** The gateway's file dir is ephemeral staging; making it
  self-clean (delete-after-ingest + an orphan sweep) is route **R9**.
- **Image pinning.** `aiogram/telegram-bot-api:latest` is used for convenience;
  pin a specific tag/digest for reproducible deploys.
