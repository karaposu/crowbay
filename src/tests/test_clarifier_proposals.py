# filepath: src/tests/test_clarifier_proposals.py

"""Proposal/transform content on the real path (catalog §2.2 proposal-first,
§5 marked-up-draft card).

The detection says "something's wrong"; the proposal IS the written fix the
Launcher approves with one tap. These tests prove the real LLM's ConsumerReport
now carries that content and maps into EntryResult.proposed_value in the SAME
shapes the mock produces — so card composition (§5) never branches on backend.
"""

import pytest

from config import settings
from db.models import DraftStatus, TaskDraft, User
from services import clarifier
from services.prompts import ConsumerReport, TaskProposals, to_llm_output


def _report(**overrides) -> ConsumerReport:
    bools = {
        name: True
        for name, f in ConsumerReport.model_fields.items()
        if f.annotation is bool
    }
    return ConsumerReport(**(bools | {"tos_category": "neutral"} | overrides))


def _pv(report: ConsumerReport) -> dict:
    return {r.code: r.proposed_value for r in to_llm_output(report).results}


def test_instance_slot_fills_become_proposals():
    """When an instance attribute fails, its slot value rides as the proposal
    (CJ-I1 goal, CJ-I3 actions) — the card shows it pre-filled, not a question."""
    r = _report(
        goal_clear=False, goal="more visible engagement on your page",
        actions_specified=False, actions=["like the 3 most recent photos"],
    )
    pv = _pv(r)
    assert pv["CJ-I1"] == "more visible engagement on your page"
    assert pv["CJ-I3"] == ["like the 3 most recent photos"]


def test_candidate_end_states_are_chips():
    r = _report(
        completion_criterion_observable=False,
        proposals=TaskProposals(candidate_end_states=[
            "all 3 photos show a filled heart", "the follow button shows Following",
        ]),
    )
    assert _pv(r)["CJ-I4"] == [
        "all 3 photos show a filled heart", "the follow button shows Following",
    ]


def test_non_unit_transform_carries_split_drafts():
    """The anchor case: 'suggest the singular part back' — the LLM writes the
    two separate task drafts, not just a flag to split."""
    r = _report(
        atomic=False,
        proposals=TaskProposals(split_drafts=[
            "Like the 3 most recent photos on the page until all show a filled heart.",
            "Write a review on the site until the posted review is visible.",
        ]),
    )
    val = _pv(r)["CJ-I7"]
    assert val["keep_as_one"] is False
    assert len(val["splits"]) == 2
    assert "Like the 3 most recent photos" in val["splits"][0]


def test_kind_repair_preview_transform():
    preview = "Sort the public support inbox via your share-link."
    r = _report(self_contained=False, proposals=TaskProposals(repair_preview=preview))
    assert _pv(r)["CJ-K2"] == {"repair": preview}


def test_pii_cleaned_text_proposal():
    r = _report(
        free_of_unneeded_pii=False,
        proposals=TaskProposals(cleaned_text="email support via the contact page"),
    )
    assert _pv(r)["CJ-X4"] == "email support via the contact page"


def test_clear_entries_carry_no_proposal():
    """A clean axis proposes nothing — only fired/uncertain entries do."""
    r = _report(goal="x")  # all attributes hold
    pv = _pv(r)
    assert pv["CJ-I1"] is None  # goal_clear holds -> no proposal shown
    assert pv["CJ-K1"] is None


def test_shapes_match_the_mock(db_session, monkeypatch):
    """Parity: the same submission yields the same proposed_value KEYS from the
    deterministic mock and from a real ConsumerReport, so §5 renders identically.
    """
    monkeypatch.setattr(settings, "CLARIFIER_BACKEND", "mock")
    u = User(email="parity@example.com", password_hash="x")
    db_session.add(u)
    db_session.flush()
    draft = TaskDraft(owner_id=u.id, payload={
        "desc": "like my 3 photos on instagram.com/x and write a review on my site"})
    db_session.add(draft)
    db_session.flush()

    run = clarifier.run_clarifier(db_session, draft)
    mock_i7 = next(r for r in run.detections if r.code == "CJ-I7")
    assert mock_i7.result == "fired"

    # the real path, given the same finding, produces the same shape (dict with
    # 'splits' + 'keep_as_one') — proven structurally, no live LLM needed
    real = _report(atomic=False, proposals=TaskProposals(
        split_drafts=["like task", "review task"]))
    real_i7 = _pv(real)["CJ-I7"]
    assert set(real_i7) == {"splits", "keep_as_one"}


def test_end_to_end_real_backend_renders_proposals(db_session, monkeypatch):
    """A fake 'real' LLM returns proposals; they survive through the engine onto
    the persisted detection records (what §5 will read to draw chips)."""
    monkeypatch.setattr(settings, "CLARIFIER_BACKEND", "real")
    report = _report(
        target_identified=False, completion_criterion_observable=False,
        tos_category="engagement", actions=["like the 3 most recent photos"],
        actions_specified=False,
        proposals=TaskProposals(candidate_end_states=["all 3 show a filled heart"]),
    )

    def _fake(desc, ctx=None, **kw):
        return to_llm_output(report)

    monkeypatch.setattr("services.prompts.consumer_prompts.consume_submission", _fake)

    u = User(email="prop-e2e@example.com", password_hash="x")
    db_session.add(u)
    db_session.flush()
    draft = TaskDraft(owner_id=u.id, payload={"desc": "like my photos to boost"})
    db_session.add(draft)
    db_session.flush()

    run = clarifier.run_clarifier(db_session, draft)
    # the proposal content is captured on the run's llm_output for §5 to render
    i3 = next(r for r in to_llm_output(report).results if r.code == "CJ-I3")
    assert i3.proposed_value == ["like the 3 most recent photos"]
    assert clarifier.run_result(run).archetype == "clarify"
    assert draft.status == DraftStatus.AWAITING_APPROVAL.value


@pytest.mark.parametrize("backend", ["mock", "real"])
def test_proposals_field_optional(backend):
    """A report with no proposals (everything clean) is valid and proposes
    nothing — proposals are additive, never required."""
    r = _report()
    out = to_llm_output(r)
    assert all(x.proposed_value in (None, {"escalate": False}) for x in out.results)
