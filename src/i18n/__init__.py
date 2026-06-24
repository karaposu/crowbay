# filepath: src/i18n/__init__.py

"""Shared internationalization (i18n): a keyed trilingual catalog + a
current-language accessor.

This module is deliberately NEUTRAL — it lives outside `bot/` so BOTH the
aiogram bot AND the FastAPI app can import it (the bot localizes its own
copy; the server later localizes notifications/errors through the same
catalog). It owns no business logic.

How the bot uses it: a per-update middleware resolves the user's language
and calls `set_current_lang(...)`. After that, `t("KEY")` — and every
`texts.NAME` access, which proxies to `t()` — renders in that language for
the rest of the update, with no per-call-site plumbing. Before the
middleware runs (or in tests/server code), the current language defaults to
English, so behavior is unchanged until a language is set.
"""

import contextvars

from i18n import en, ru, tr

LANGUAGES: tuple[str, ...] = ("en", "tr", "ru")
DEFAULT_LANG = "en"

# Shown on the language picker — each in its own script, so a user can
# recognize their language before any language is chosen.
LANGUAGE_NAMES = {"en": "English", "tr": "Türkçe", "ru": "Русский"}
LANGUAGE_FLAGS = {"en": "🇬🇧", "tr": "🇹🇷", "ru": "🇷🇺"}

_CATALOG: dict[str, dict[str, str]] = {"en": en.STRINGS, "tr": tr.STRINGS, "ru": ru.STRINGS}

# The current request's language. Set by the bot's LanguageMiddleware per
# update (ContextVars are isolated per asyncio task, so concurrent users
# don't bleed into each other). Defaults to English when unset.
_current_lang: contextvars.ContextVar[str] = contextvars.ContextVar(
    "current_lang", default=DEFAULT_LANG
)


def normalize(lang: str | None) -> str:
    """Coerce any input to one of our supported language codes (else EN)."""
    if not lang:
        return DEFAULT_LANG
    base = lang.lower().split("-")[0]
    return base if base in LANGUAGES else DEFAULT_LANG


def resolve_language_code(code: str | None) -> str | None:
    """Map Telegram's `from_user.language_code` to one of ours, or None when
    it isn't a language we support (so the caller can fall back / ask)."""
    if not code:
        return None
    base = code.lower().split("-")[0]
    return base if base in LANGUAGES else None


def set_current_lang(lang: str | None) -> None:
    _current_lang.set(normalize(lang))


def get_current_lang() -> str:
    return _current_lang.get()


def t(key: str, lang: str | None = None, /, **fmt: object) -> str:
    """Render a catalog key in `lang` (or the current language if omitted).

    Falls back EN on a missing language and to a loud `⟦KEY⟧` marker on a
    missing key (never silent). Applies `.format(**fmt)` only when keyword
    values are passed — bare `t("KEY")` returns the raw (possibly
    placeholder-bearing) string so existing `texts.X.format(...)` call sites
    keep working unchanged.
    """
    lang = normalize(lang) if lang else get_current_lang()
    table = _CATALOG.get(lang, _CATALOG[DEFAULT_LANG])
    s = table.get(key)
    if s is None:
        s = _CATALOG[DEFAULT_LANG].get(key, f"⟦{key}⟧")
    return s.format(**fmt) if fmt else s


def missing_keys() -> dict[str, list[str]]:
    """Completeness guard: keys present in EN but missing per language.

    Empty dict == every language covers the English key set. Cheap enough to
    assert in a test as the catalog grows (the deferred 'P12' guard)."""
    base = set(en.STRINGS)
    out: dict[str, list[str]] = {}
    for lang in LANGUAGES:
        gap = sorted(base - set(_CATALOG[lang]))
        if gap:
            out[lang] = gap
    return out
