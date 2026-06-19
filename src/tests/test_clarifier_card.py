# filepath: src/tests/test_clarifier_card.py

"""Card composition (BOM §5): the deterministic RunResult -> CardPayload
renderer. NO LLM — same run, same card (the consent record, §5.4). One test
per archetype plus the consent/structure invariants, driven by the mock.
"""

import pytest

from config import settings
from db.models import TaskDraft, User
from schemas.clarifier import CardPayload
from services import clarifier
from services.clarifier_card import build_card


@pytest.fixture(autouse=True)
def _mock(monkeypatch):
    monkeypatch.setattr(settings, "CLARIFIER_BACKEND", "mock")
    monkeypatch.setattr(settings, "CLARIFIER_RUNS_PER_USER_PER_HOUR", 100000)
    monkeypatch.setattr(settings, "CLARIFIER_TOS_KILLED_ROWS", [])


def _card(db, desc: str, **payload) -> CardPayload:
    u = db.query(User).filter_by(email="card@example.com").first()
    if u is None:
        u = User(email="card@example.com", password_hash="x")
        db.add(u)
        db.flush()
    d = TaskDraft(owner_id=u.id, payload={"desc": desc, **payload})
    db.add(d)
    db.flush()
    run = clarifier.run_clarifier(db, d)
    # the engine persists the card on the run (consent record)
    assert run.card_payload is not None
    return CardPayload.model_validate(run.card_payload)


# --- the five archetypes ---


def test_green_card_is_a_receipt(db_session):
    card = _card(
        db_session,
        "Open instagram.com/crowdjump and like the 3 most recent photos "
        "until all 3 show a filled heart, in one session",
    )
    assert card.archetype == "green"
    assert not card.cta_locked  # one-tap launch
    assert not any(i.blocking for i in card.items)  # nothing to answer
    assert card.freeze_notice  # approvable -> freeze shown
    # engagement disclosure still rides on a green card (warn never blocks)
    assert any("rules prohibit paid engagement" in w for w in card.warnings)


def test_clarify_card_proposes_and_asks(db_session):
    card = _card(db_session, "check my instagram page and like photos to give me a boost",
                 num_jumpers=20, you_earn=1.0)
    assert card.archetype == "clarify"
    assert card.cta_locked  # a blocking question exists
    # the missing target is a blocking question with a free-text escape
    targets = [i for i in card.items if i.entry_code == "CJ-I2"]
    assert targets and targets[0].blocking
    assert any(c.kind == "escape" for c in targets[0].chips)
    # proposed actions appear pre-filled in the restatement (not asked)
    do_lines = [d for d in card.restatement if d.slot == "actions"]
    assert do_lines and "like" in do_lines[0].text.lower()


def test_transform_card_leads_with_the_split(db_session):
    card = _card(db_session, "like my 3 photos on instagram.com/x and write a review on my site")
    assert card.archetype == "transform"
    lead = card.items[0]
    assert lead.entry_code == "CJ-I7"
    assert "separate jobs" in lead.text.lower()
    # the split drafts are written out + a launch-all choice chip
    assert any(c.label.startswith("🚀 Launch all") for c in lead.chips)


def test_decline_repair_card_offers_the_reduced_version(db_session):
    card = _card(db_session, "log into my account and clean my inbox")
    assert card.archetype == "decline_repair"
    lead = card.items[0]
    assert lead.entry_code == "CJ-K2" and lead.severity == "gate"
    assert "self-contained" in lead.text  # names the rule
    assert any("reduced version" in c.label for c in lead.chips)  # the repair path
    assert card.cta_locked  # can't launch as written


def test_decline_card_renders_alone(db_session):
    card = _card(db_session, "make my song famous")
    assert card.archetype == "decline"
    assert len(card.items) == 1  # the decline alone, no proposals beside it
    assert card.items[0].entry_code == "CJ-K4"
    assert not card.restatement  # no marked-up draft on a hard decline


def test_hold_card_is_a_review_notice(db_session):
    card = _card(db_session, "like and share my campaign page pinned post")
    assert card.archetype == "hold"
    assert "reviewer" in card.items[0].text.lower()
    assert card.cta_locked


# --- consent + structure invariants (catalog §5.2) ---


def test_replacement_diffs_carry_the_original(db_session):
    """The Launcher's original must be reconstructible from the card alone —
    the schema enforces it; here we confirm a real run produces valid diffs."""
    card = _card(db_session, "give me a boost on instagram.com/x by liking stuff")
    for d in card.restatement:
        if d.kind == "replacement":
            assert d.original  # validator would have rejected otherwise


def test_card_is_deterministic(db_session):
    """Same run -> identical card (the consent record must be reproducible)."""
    u = db_session.query(User).filter_by(email="card@example.com").first() or \
        User(email="card@example.com", password_hash="x")
    if u.id is None:
        db_session.add(u)
        db_session.flush()
    d = TaskDraft(owner_id=u.id, payload={"desc": "check my instagram page and like photos"})
    db_session.add(d)
    db_session.flush()
    run = clarifier.run_clarifier(db_session, d)
    from services.clarifier import build_live_card
    a = build_live_card(run).model_dump()
    b = build_live_card(run).model_dump()
    assert a == b


def test_question_budget_capped(db_session):
    """No card shows more than the configured blocking-question cap."""
    card = _card(db_session, "do something for me")  # maximally vague
    blocking = [i for i in card.items if i.blocking]
    assert len(blocking) <= settings.CLARIFIER_QUESTION_CAP


def test_preview_line_passthrough():
    """build_card forwards the audience preview the endpoint layer computes."""
    from schemas.clarifier import EffectiveSlots, NormalizedSlots, RunResult
    rr = RunResult(catalog_version="1.3", backend="mock", submission_hash="h",
                   results=[], slots=NormalizedSlots(), archetype="green")
    card = build_card(rr, slots=EffectiveSlots.from_llm(rr.slots),
                      preview_line="👥 Matching right now: fewer than 10")
    assert card.preview_line == "👥 Matching right now: fewer than 10"
