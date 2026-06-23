# filepath: src/config.py

import sys
from pathlib import Path

from pydantic import ValidationError, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

SRC_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SRC_DIR.parent


class Settings(BaseSettings):
    """All configuration. The only place environment variables are read."""

    model_config = SettingsConfigDict(
        env_file=PROJECT_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    SECRET_KEY: str
    # Shared secret for the bot -> API trust bridge (/auth/telegram).
    # None disables the endpoint.
    BOT_BRIDGE_SECRET: str | None = None
    # Fernet key for encrypting KYC proof bytes at rest (services/crypto.py). A
    # urlsafe-base64 32-byte key; None = derive deterministically from SECRET_KEY
    # (dev/test convenience). PRODUCTION should set a dedicated key so it can be
    # rotated independently of SECRET_KEY.
    PROOF_ENCRYPTION_KEY: str | None = None
    DATABASE_URL: str = f"sqlite:///{SRC_DIR / 'db' / 'data' / 'crowdjump.db'}"
    ACCESS_TOKEN_MINUTES: int = 30
    REFRESH_TOKEN_DAYS: int = 14
    EMAIL_TOKEN_HOURS: int = 48
    # --- bootstrap admin (the Operator's Seat has no public signup) ---
    # The FIRST staff admin, seeded idempotently by `python -m db.seed_admin`.
    # The password comes from the environment (.env, gitignored) — NEVER committed
    # source, since anything committed lives in git history forever. Leaving
    # ADMIN_PASSWORD unset disables the seed.
    ADMIN_EMAIL: str = "admin@crowdjump.com"
    ADMIN_NAME: str = "admin"
    ADMIN_PASSWORD: str | None = None
    ENV: str = "dev"
    LOG_LEVEL: str = "INFO"
    # --- Telegram bot (separate process; the bot is a pure API client) ---
    BOT_TOKEN: str | None = None
    API_BASE_URL: str = "http://localhost:8000"
    TG_FILE_LIMIT_MB: int = 750  # max recording MB; sanity ceiling (gateway lifted the 20MB cap)
    # Proof uploads stay stubbed until the verification component lands.
    PROOF_UPLOAD_ENABLED: bool = False
    # --- Self-hosted Telegram gateway (Local Bot API Server; docker-compose) ---
    # Infra knobs for the co-located gateway (routes R1+R5). Both default to the
    # current public-API behaviour; they are the wiring points the next routes use.
    # The gateway URL the aiogram bot session points at (wired in bot/main.py,
    # route R2). None = use the public Bot API (the default).
    TELEGRAM_API_BASE: str | None = None
    # Where the gateway writes downloaded files, as the BACKEND sees the shared
    # volume; the backend reads proof bytes by the local path getFile returns in
    # --local mode — consumed by the ingest path in route R4.
    TG_BOT_API_FILE_DIR: str | None = None

    # --- email delivery ---
    EMAIL_BACKEND: str = "console"  # "console" (log only) | "smtp"
    SMTP_HOST: str | None = None
    SMTP_PORT: int = 587
    SMTP_USER: str | None = None
    SMTP_PASSWORD: str | None = None
    EMAIL_FROM: str | None = None  # defaults to SMTP_USER
    PUBLIC_BASE_URL: str = "http://localhost:8000"  # used in emailed links

    # --- SMS / phone verification ---
    SMS_BACKEND: str = "mock"  # "mock" (Twilio-shaped, logs) | "twilio"
    TWILIO_ACCOUNT_SID: str | None = None
    TWILIO_AUTH_TOKEN: str | None = None
    TWILIO_FROM_NUMBER: str | None = None
    SMS_CODE_TTL_MINUTES: int = 10
    SMS_RESEND_COOLDOWN_SECONDS: int = 60
    SMS_MAX_ATTEMPTS: int = 5

    # --- matching + notifications ---
    MATCH_CONFIDENCE_MIN: float = 0.8  # attribute rows below this don't count
    MATCH_NOTIFY_CAP: int = 50  # max Jumpers notified per launch
    AUDIENCE_PRIVACY_FLOOR: int = 10  # below this, preview says "fewer than N"
    BROWSE_SCAN_LIMIT: int = 200  # open tasks scanned for the eligible feed
    NOTIFY_BACKEND: str = "console"  # "console" (log) | "telegram" (real sends)

    # --- clarifier (task-consumer LLM; devdocs/scoped/be/clarifier/bom.md) ---
    # "off" = clients use today's direct launch flow; "mock" = deterministic
    # catalog-shaped backend (the MVP product, keyless); "real" = LLM API.
    CLARIFIER_BACKEND: str = "off"
    CLARIFIER_API_KEY: str | None = None  # required when CLARIFIER_BACKEND="real"
    CLARIFIER_MODEL: str | None = None  # vendor model id; required when "real"
    # Knobs mirror task_consumer_catalog.md §4 provisional constants — every
    # value below is uncalibrated until ~100 real submissions exist.
    CLARIFIER_MIN_TASK_CHARS: int = 12  # CJ-X3 code half
    CLARIFIER_QUESTION_CAP: int = 3  # blocking questions per card (§5)
    CLARIFIER_RUNS_PER_USER_PER_HOUR: int = 20  # token-abuse guard (429 beyond)
    # Drafts persist indefinitely at MVP; retention POLICY is open (PII posture,
    # finding's T7). The knob ships so enabling cleanup is config, not code.
    CLARIFIER_DRAFT_TTL_DAYS: int | None = None
    # Operator gate for CJ-K3 holds — no admin/roles component exists yet;
    # these user ids may resolve held drafts. Migrates to real roles later.
    OPERATOR_USER_IDS: list[int] = []
    # Per-row kill-switch (ToS matrix v1, ratified): a listed tos_category is
    # gated instantly — incident playbook step 1. E.g. ["engagement"].
    CLARIFIER_TOS_KILLED_ROWS: list[str] = []
    # Mock-backend latency injection (ms) for the slow-backend simulation (§8).
    CLARIFIER_MOCK_LATENCY_MS: int = 0

    # --- settlement / the money loop (launchable-MVP step 1) ---
    # The backend that moves OUTWARD value when a task settles. The ledger,
    # escrow-hold, release, and the exactly-once gate are SHARED across
    # backends; only the final send differs (settlement-payout-refund finding).
    # "off" = today's behaviour (tasks launch unfunded); "points" = the
    # internal throwaway test currency, settles with no send; "real_crypto" =
    # on-chain send (the coin — TON first, USDT later — is per-row in
    # Payment.coin_ticker; the send itself lands with the TON rail, step 9).
    SETTLEMENT_BACKEND: str = "off"  # "off" | "points" | "real_crypto"
    # The platform's commission, OFF-THE-TOP: the Jumper nets you_earn − (you_earn ×
    # rate). A string parsed to Decimal where used (exact money math). Stamped onto each
    # task at funding (services.funding) so a rate change applies only to NEW tasks;
    # in-flight tasks settle under the rate they were funded with. "0" = no commission.
    COMMISSION_RATE: str = "0"

    @model_validator(mode="after")
    def _clarifier_real_needs_credentials(self) -> "Settings":
        if self.CLARIFIER_BACKEND == "real" and not (
            self.CLARIFIER_API_KEY and self.CLARIFIER_MODEL
        ):
            raise ValueError(
                "CLARIFIER_BACKEND='real' requires CLARIFIER_API_KEY and CLARIFIER_MODEL"
            )
        return self

    # Dev web client origins. Starlette matches each EXACTLY, so the loopback
    # hostname variants are listed explicitly: `python -m http.server` binds :: and
    # prints the http://[::]:5174 URL, while browsers may resolve localhost to either
    # IP family. localhost / 127.0.0.1 / [::] / [::1] all point at the same dev server.
    CORS_ORIGINS: list[str] = [
        # fe/ — the member dev web client (:5173)
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        # fe-admin/ — the staff dashboard / Operator's Seat (:5174)
        "http://localhost:5174",
        "http://127.0.0.1:5174",
        "http://[::]:5174",
        "http://[::1]:5174",
        "http://localhost:8080",
    ]


try:
    settings = Settings()
except ValidationError as e:
    _missing = ", ".join(str(err["loc"][0]) for err in e.errors())
    sys.exit(
        f"Configuration error — missing or invalid: {_missing}. "
        "Copy .env.example to .env and fill in the values."
    )
