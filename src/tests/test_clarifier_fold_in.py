# filepath: src/tests/test_clarifier_fold_in.py

"""Card resolution fold-in (the 2026-06-16 card-resolution-fold-in finding).

These are the regression tests whose ABSENCE let the bug ship green: the prior
suite only ever called `approve` directly, never asserting the rendered card
AFTER a tap. Each test here checks the card the Launcher actually sees once a
chip is tapped — the ✓ fold, the shrinking question list, the CTA gate — plus
the structural guarantees behind it (one blocking predicate; the launched task
binds the Launcher's answer, not the AI's original — the "evil twin" kill).

Driven end-to-end through the HTTP surface with the deterministic mock, because
the fold spans the engine (effective_slots), the renderer (build_card), the
lifecycle (approve), and the read endpoint (_to_read rebuilds live).
"""

import pytest

from config import settings
from db.models import Task

# A vague task the mock turns into a clarify card with three blocking
# questions: CJ-I1 (goal), CJ-I2 (target), CJ-I4 (end_state).
_VAGUE = "check my instagram page and like photos to give me a boost"

# entry code -> the normal-form slot it fills, for the slot-bearing questions.
_SLOT_OF = {"CJ-I2": "target", "CJ-I4": "end_state", "CJ-I1": "goal"}


@pytest.fixture(autouse=True)
def _mock_backend(monkeypatch):
    monkeypatch.setattr(settings, "CLARIFIER_BACKEND", "mock")
    monkeypatch.setattr(settings, "CLARIFIER_RUNS_PER_USER_PER_HOUR", 100000)
    monkeypatch.setattr(settings, "CLARIFIER_TOS_KILLED_ROWS", [])
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [])


def _task(desc, **over):
    return {"desc": desc, "total_budget": 50, "you_earn": 1, "num_jumpers": 10, **over}


def _create(client, headers, desc=_VAGUE):
    d = client.post("/tasks/drafts", json=_task(desc), headers=headers).json()
    assert d["card"]["archetype"] == "clarify" and d["blocking_remaining"]
    return d


def _resolve(client, headers, draft_id, code, value, kind="typed-answer"):
    r = client.post(f"/tasks/drafts/{draft_id}/resolutions",
                    json={"entry_code": code, "kind": kind, "value": value},
                    headers=headers)
    assert r.status_code == 200, r.text
    return r.json()


def _diff_for(card, slot):
    return next((d for d in card["restatement"] if d["slot"] == slot), None)


# --- the visible fold (the symptom the user noticed) -------------------------


def test_one_tap_folds_in_and_drops_the_question(client, register):
    """Tapping ONE question folds it into the draft as a ✓ line (resolved,
    launcher-sourced, with change/revert chips) and removes it from the question
    list — while the OTHER questions stay open and the CTA stays locked."""
    headers, _ = register("fold1@example.com")
    d = _create(client, headers)
    draft_id = d["id"]
    before = set(d["blocking_remaining"])
    assert {"CJ-I2", "CJ-I4"} <= before  # the empty slot-questions (goal is filled)

    _resolve(client, headers, draft_id, "CJ-I2", "instagram.com/me")
    card = client.get(f"/tasks/drafts/{draft_id}", headers=headers).json()["card"]

    # the answered question is gone from the question zone ...
    assert not any(i["entry_code"] == "CJ-I2" for i in card["items"])
    # ... and folded into the restatement as a ✓ launcher line, the resolved-mark
    # carrying value + kind + source, with the edit chips
    folded = _diff_for(card, "target")
    assert folded["resolved"] is True and folded["source"] == "launcher"
    assert folded["value"] == "instagram.com/me"
    assert folded["resolution_kind"] == "typed-answer"
    assert "instagram.com/me" in folded["text"]
    assert {c["kind"] for c in folded["chips"]} == {"escape", "revert"}

    # the other two questions remain, and the CTA is still locked
    still = client.get(f"/tasks/drafts/{draft_id}", headers=headers).json()
    assert set(still["blocking_remaining"]) == before - {"CJ-I2"}
    assert still["card"]["cta_locked"] is True


def test_resolving_all_questions_unlocks_the_cta(client, register):
    headers, _ = register("fold2@example.com")
    d = _create(client, headers)
    draft_id = d["id"]
    for code in list(d["blocking_remaining"]):
        _resolve(client, headers, draft_id, code, "instagram.com/me")

    final = client.get(f"/tasks/drafts/{draft_id}", headers=headers).json()
    assert final["blocking_remaining"] == []
    assert final["card"]["cta_locked"] is False
    assert not any(i["blocking"] for i in final["card"]["items"])


# --- a task the AI can't parse must NOT be silently launchable ---------------


def test_unparseable_task_is_blocked_by_a_catch_all(client, register):
    """When the AI flags a task as too vague (CJ-X3), the engine suppresses the
    per-slot questions — so the card must render the one catch-all question and
    lock the CTA. A vague task slipping through to launchable would defeat the
    clarifier's whole purpose."""
    headers, _ = register("vague@example.com")
    d = client.post("/tasks/drafts", json=_task("do something for me"),
                    headers=headers).json()
    card = d["card"]
    assert card["archetype"] == "clarify"
    assert card["cta_locked"] is True
    assert d["blocking_remaining"] == ["CJ-X3"]
    assert [i["entry_code"] for i in card["items"] if i["blocking"]] == ["CJ-X3"]
    # approve is refused until the catch-all is answered
    assert client.post(f"/tasks/drafts/{d['id']}/approve",
                       headers=headers).status_code == 409


# --- goal is non-binding: an AI-inferred goal is shown, not gated ------------


def test_ai_inferred_goal_is_shown_but_does_not_block_launch(client, register):
    """A goal the AI inferred is surfaced as a restatement line for the Launcher
    to see and correct, but it does NOT gate launch (goal is non-binding
    context). Only a genuinely empty goal is asked as a question."""
    headers, _ = register("goal@example.com")
    d = _create(client, headers)

    # the AI inferred a goal -> it appears in the restatement with a value ...
    goal_diff = _diff_for(d["card"], "goal")
    assert goal_diff is not None and goal_diff["value"]
    # ... but it is NOT a blocking question (doesn't gate the CTA)
    assert "CJ-I1" not in d["blocking_remaining"]
    assert not any(i["entry_code"] == "CJ-I1" for i in d["card"]["items"])


# --- the resolved-mark: kind + value + source, machine-readable --------------


def test_resolved_mark_carries_kind_value_and_source(client, register):
    """The fold mark is structured, not just text: a typed answer and an
    accepted chip differ in `resolution_kind`; each carries its `value`; an
    AI-filled slot the Launcher never touched stays source=llm, kind=None."""
    headers, _ = register("mark@example.com")
    d = _create(client, headers)
    draft_id = d["id"]

    _resolve(client, headers, draft_id, "CJ-I2", "instagram.com/me",
             kind="typed-answer")
    _resolve(client, headers, draft_id, "CJ-I4", "all 3 show a filled heart",
             kind="accepted-chip")
    card = client.get(f"/tasks/drafts/{draft_id}", headers=headers).json()["card"]

    target = _diff_for(card, "target")
    assert target["source"] == "launcher" and target["resolved"] is True
    assert target["value"] == "instagram.com/me"
    assert target["resolution_kind"] == "typed-answer"

    end = _diff_for(card, "end_state")
    assert end["value"] == "all 3 show a filled heart"
    assert end["resolution_kind"] == "accepted-chip"

    # the AI-filled actions slot: structured (list) value, source llm, no kind
    actions = _diff_for(card, "actions")
    assert actions["source"] == "llm" and actions["resolved"] is False
    assert actions["resolution_kind"] is None
    assert actions["value"] == ["like the 3 most recent photos"]


# --- gate-correctness: ONE blocking predicate (the two used to disagree) -----


def test_cta_lock_tracks_the_blocking_predicate_across_taps(client, register):
    """The card's own cta_locked and the lifecycle's blocking_remaining are now
    the same computation — they must agree after every tap. Their disagreement
    the moment an answer was recorded WAS the original bug."""
    headers, _ = register("gate@example.com")
    d = _create(client, headers)
    draft_id = d["id"]
    codes = list(d["blocking_remaining"])

    for code in codes:
        view = client.get(f"/tasks/drafts/{draft_id}", headers=headers).json()
        assert view["card"]["cta_locked"] is bool(view["blocking_remaining"])
        _resolve(client, headers, draft_id, code, "instagram.com/me")

    view = client.get(f"/tasks/drafts/{draft_id}", headers=headers).json()
    assert view["card"]["cta_locked"] is bool(view["blocking_remaining"]) is False


# --- data-fidelity: approve binds the Launcher's answer (the evil-twin kill) --


def test_approve_binds_the_launchers_answer_not_the_ai_original(
    client, register, db_session
):
    """The launched task must carry what the Launcher typed — NOT the AI's
    original (empty) slots. A card-only fix would show the answer yet copy the
    original onto the task; this asserts the answer reaches the task."""
    headers, _ = register("evil@example.com")
    d = _create(client, headers)
    draft_id = d["id"]

    answers = {"CJ-I2": "instagram.com/SPECIAL", "CJ-I4": "MY-ENDSTATE"}
    for code in list(d["blocking_remaining"]):
        _resolve(client, headers, draft_id, code, answers.get(code, "x"))

    a = client.post(f"/tasks/drafts/{draft_id}/approve", headers=headers)
    assert a.status_code == 201, a.text
    task = db_session.get(Task, a.json()["id"])

    # every typed answer landed in the launched task's normal-form slots
    assert task.normalized_slots["target"] == "instagram.com/SPECIAL"
    assert task.normalized_slots["end_state"] == "MY-ENDSTATE"
    # AI-filled slots the Launcher never touched are preserved as-is
    assert task.normalized_slots["actions"] == ["like the 3 most recent photos"]
    assert task.normalized_slots["goal"] == "more visible engagement on your page"


# --- editability: revert + idempotent re-tap (mis-tap correction) ------------


def test_revert_reopens_the_question_and_relocks(client, register):
    headers, _ = register("revert@example.com")
    d = _create(client, headers)
    draft_id = d["id"]

    _resolve(client, headers, draft_id, "CJ-I2", "instagram.com/me")
    assert "CJ-I2" not in client.get(
        f"/tasks/drafts/{draft_id}", headers=headers).json()["blocking_remaining"]

    # ↺ revert drops the folded answer → the question comes back, slot empties
    _resolve(client, headers, draft_id, "CJ-I2", None, kind="revert")
    view = client.get(f"/tasks/drafts/{draft_id}", headers=headers).json()
    assert "CJ-I2" in view["blocking_remaining"]
    assert any(i["entry_code"] == "CJ-I2" for i in view["card"]["items"])
    # the ✓ fold is gone — the slot is back to the empty pending marker
    target = _diff_for(view["card"], "target")
    assert target["resolved"] is False and "❓" in target["text"]
    assert view["card"]["cta_locked"] is True


def test_empty_typed_answer_is_rejected_and_does_not_unlock(client, register):
    """An empty/whitespace typed answer must not half-resolve a question — it
    would drop the question and unlock the CTA while the slot stays empty. The
    boundary rejects it; the question and the lock stay put."""
    headers, _ = register("empty@example.com")
    d = _create(client, headers)
    draft_id = d["id"]
    before = client.get(f"/tasks/drafts/{draft_id}", headers=headers).json()

    for blank in ("", "   "):
        r = client.post(f"/tasks/drafts/{draft_id}/resolutions",
                        json={"entry_code": "CJ-I2", "kind": "typed-answer",
                              "value": blank}, headers=headers)
        assert r.status_code == 422, r.text

    after = client.get(f"/tasks/drafts/{draft_id}", headers=headers).json()
    assert after["blocking_remaining"] == before["blocking_remaining"]
    assert after["card"]["cta_locked"] is True
    assert any(i["entry_code"] == "CJ-I2" for i in after["card"]["items"])


def test_retap_is_idempotent_and_overwrites(client, register):
    headers, _ = register("retap@example.com")
    d = _create(client, headers)
    draft_id = d["id"]

    _resolve(client, headers, draft_id, "CJ-I2", "instagram.com/first")
    after_first = client.get(f"/tasks/drafts/{draft_id}",
                             headers=headers).json()["blocking_remaining"]
    _resolve(client, headers, draft_id, "CJ-I2", "instagram.com/second")
    view = client.get(f"/tasks/drafts/{draft_id}", headers=headers).json()

    # a re-tap overwrites (single-valued per slot) — no double-count, latest wins
    assert view["blocking_remaining"] == after_first
    assert "instagram.com/second" in _diff_for(view["card"], "target")["text"]


# --- consent snapshot: the approved card is re-persisted from run + answers ---


def test_approval_persists_the_folded_card_as_the_consent_snapshot(
    client, register, db_session
):
    """At approval the persisted card_payload is the FOLDED card (the answers
    folded in), not the run-time card — the §5.4 consent record, reproducible
    from the run + recorded answers."""
    headers, _ = register("consent@example.com")
    d = _create(client, headers)
    draft_id = d["id"]
    for code in list(d["blocking_remaining"]):
        _resolve(client, headers, draft_id, code, "instagram.com/me")
    client.post(f"/tasks/drafts/{draft_id}/approve", headers=headers)

    from db.models import ClarifierRun, TaskDraft
    draft = db_session.get(TaskDraft, draft_id)
    run = db_session.get(ClarifierRun, draft.runs[-1].id)
    snapshot = run.card_payload
    assert snapshot["cta_locked"] is False
    assert not any(i["blocking"] for i in snapshot["items"])
    assert any(diff.get("resolved") for diff in snapshot["restatement"])


# --- the structural lock: effective_slots is the SINGLE slot read-path -------


def test_effective_slots_is_the_single_read_path(db_session):
    """The evil-twin guarantee, asserted structurally. A recorded answer enters
    through `effective_slots` ONLY: the raw run.normalized_slots is unchanged by
    a resolution, yet all three consumers (the card renderer, the blocking
    predicate, and the approval-to-task copy) reflect the answer — because each
    reads through the one contract, and there is no other path."""
    from db.models import TaskDraft, User
    from services import clarifier
    from services import clarifier_drafts as drafts
    from services.clarifier import (
        build_live_card,
        effective_slots,
        unresolved_blocking,
    )

    u = User(email="contract@example.com", password_hash="x")
    db_session.add(u)
    db_session.flush()
    d = TaskDraft(owner_id=u.id, payload=_task(_VAGUE))
    db_session.add(d)
    db_session.flush()
    run = clarifier.run_clarifier(db_session, d)
    assert "CJ-I2" in unresolved_blocking(run)  # target asked, slot empty

    drafts.add_resolution(db_session, u, d.id, "CJ-I2", "typed-answer",
                          "instagram.com/contract")

    # the ONE overlay carries the answer, tagged as the Launcher's ...
    eff = effective_slots(run)
    assert eff.target.value == "instagram.com/contract"
    assert eff.target.source == "launcher"
    # ... while the raw physical store is UNCHANGED (the contract is a view, not
    # a write — so anything reading raw would still see the AI's empty slot) ...
    assert run.normalized_slots["target"] is None
    # ... and every consumer reflects the answer solely through the contract:
    assert "CJ-I2" not in unresolved_blocking(run)                      # predicate
    card = build_live_card(run)                                         # renderer
    assert any(df.slot == "target" and df.resolved for df in card.restatement)
    assert effective_slots(run).normalized().target == "instagram.com/contract"  # approve copy


def test_build_card_requires_the_slot_view():
    """The renderer cannot be called without the read-contract view — there is
    no silent fallback to the raw rr.slots, so no caller can draw an un-merged
    value by omission."""
    from schemas.clarifier import NormalizedSlots, RunResult
    from services.clarifier_card import build_card
    rr = RunResult(catalog_version="1.3", backend="mock", submission_hash="h",
                   results=[], slots=NormalizedSlots(), archetype="green")
    with pytest.raises(TypeError):
        build_card(rr)  # slots is a required keyword
