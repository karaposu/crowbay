"""i18n: catalog completeness guard + the language read/write endpoint.

The completeness test is the cheap guard against silent English islands as the
copy grows (every catalog key must exist in every language)."""

import i18n
from i18n import t


def test_catalog_complete_across_languages():
    # Every EN key is present in TR and RU (no missing translations).
    assert i18n.missing_keys() == {}


def test_accessor_fallbacks():
    # Unknown language falls back to English.
    assert t("WELCOME", "xx") == t("WELCOME", "en")
    # Unknown key is loud, not silent.
    assert t("NOPE_NOT_A_REAL_KEY") == "⟦NOPE_NOT_A_REAL_KEY⟧"
    # Placeholder formatting applies only when kwargs are passed.
    assert "#7" in t("LAUNCH_DONE", "en", task_id=7, num_jumpers=3)


def test_resolve_language_code():
    assert i18n.resolve_language_code("tr-TR") == "tr"
    assert i18n.resolve_language_code("ru") == "ru"
    assert i18n.resolve_language_code("fr") is None  # unsupported
    assert i18n.resolve_language_code(None) is None


def test_language_read_write_endpoint(client, register):
    headers, _ = register("lang@example.com")

    # default: not chosen yet
    me = client.get("/users/me", headers=headers).json()
    assert me["language"] is None

    # set it
    r = client.post("/users/me/language", headers=headers, json={"language": "tr"})
    assert r.status_code == 200, r.text
    assert r.json()["language"] == "tr"

    # reflected on /me (so the bot middleware reads it back)
    me = client.get("/users/me", headers=headers).json()
    assert me["language"] == "tr"

    # invalid language rejected
    r = client.post("/users/me/language", headers=headers, json={"language": "xx"})
    assert r.status_code == 422, r.text
