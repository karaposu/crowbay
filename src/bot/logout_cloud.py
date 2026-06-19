# filepath: src/bot/logout_cloud.py

"""One-time migration helper for route R2 (point the bot at the local gateway).

Telegram requires a bot to log OUT of its cloud Bot API server before it can run
against a self-hosted local server. Run this ONCE when switching the bot token
from the cloud to the gateway:

    python -m bot.logout_cloud      (or: make bot-logout)

After a successful logout, start the bot against the gateway (set
TELEGRAM_API_BASE, then `make bot` / `make up-bot`). Note: you cannot log back
into the cloud Bot API for ~10 minutes after logging out.
"""

import asyncio
import sys

from aiogram import Bot

from config import settings


async def main() -> None:
    if not settings.BOT_TOKEN:
        sys.exit("BOT_TOKEN missing — set it in .env (get one from @BotFather).")

    # A default session = the CLOUD Bot API (api.telegram.org). We must log out
    # there, NOT on the local gateway — so this deliberately uses no custom session.
    bot = Bot(token=settings.BOT_TOKEN)
    try:
        await bot.log_out()
        print(
            "Logged out of the cloud Bot API. You can now run the bot against the "
            "local gateway (set TELEGRAM_API_BASE). Cloud login is blocked ~10 min."
        )
    except Exception as exc:
        sys.exit(f"logOut failed: {exc}")
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
