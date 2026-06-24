# filepath: src/bot/texts.py

"""User-facing bot strings, resolved through the shared i18n catalog.

This module is now a thin PROXY. Every former string constant
(`texts.WELCOME`, `texts.LAUNCH_SUMMARY`, …) is looked up in `i18n` for the
CURRENT language — the one the bot's LanguageMiddleware set for this update
(English until a language is set). So the existing `texts.NAME` call sites
keep working unchanged AND become language-aware for free; `texts.X.format(...)`
still works because the proxy returns the raw template string for the current
language.

Only the emoji maps (language-independent) and `friendly_api_error` live as
real module attributes; every former string constant falls through
`__getattr__` to the catalog (`src/i18n/en.py` is the source-of-truth key set).
"""

from bot.api_client import ApiError, ApiUnreachable
from i18n import t
from i18n.en import STRINGS as _KEYS

# --- status emoji (language-independent; stay as real attributes) -----------

STATUS_EMOJI = {
    "pending": "⏳",
    "active": "🏃",
    "submitted": "📨",
    "verified": "✅",
    "rejected": "❌",
    "forfeited": "🏳️",
}

TASK_STATUS_EMOJI = {
    "open": "🟢",
    "full": "🔵",
    "completed": "✅",
    "cancelled": "⚫",
    "disputed": "⚠️",
    "draft": "📝",
}


def __getattr__(name: str) -> str:
    """Resolve a former string constant to the current language's catalog
    entry. Only real catalog keys proxy; an unknown name still raises
    AttributeError (so typos surface as errors, not silent markers)."""
    if name in _KEYS:
        return t(name)
    raise AttributeError(f"module 'bot.texts' has no attribute {name!r}")


def friendly_api_error(exc: Exception) -> str:
    if isinstance(exc, ApiUnreachable):
        return t("API_UNREACHABLE")
    if isinstance(exc, ApiError):
        # The API's detail strings are server-side English for now (tier-2);
        # the wrapper is localized.
        return t("API_ERROR_PREFIX", detail=exc.detail)
    return t("GENERIC_ERROR")
