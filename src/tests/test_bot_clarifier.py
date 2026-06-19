# filepath: src/tests/test_bot_clarifier.py

"""Bot §7: the launch flow branches into the clarifier draft and renders the
card. Real handlers + real API (ASGI in-process) + the deterministic mock
backend; duck-typed Telegram fakes (same harness as test_bot_flows).
"""

import httpx
import pytest

from app import app
from bot.api_client import ApiClient
from bot.flows import card as card_view
from bot.flows import launch as lf
from config import settings
from tests.test_bot_flows import FakeMessage, FakeQuery, FakeState, FakeUser


@pytest.fixture(autouse=True)
def _mock_backend(monkeypatch):
    monkeypatch.setattr(settings, "CLARIFIER_BACKEND", "mock")
    monkeypatch.setattr(settings, "CLARIFIER_RUNS_PER_USER_PER_HOUR", 100000)
    monkeypatch.setattr(settings, "CLARIFIER_TOS_KILLED_ROWS", [])


@pytest.fixture()
async def api():
    c = ApiClient("http://test", "test-bridge-secret", transport=httpx.ASGITransport(app=app))
    yield c
    await c.close()


def _at_confirm(user, desc: str) -> FakeState:
    s = FakeState()
    s._state = lf.LaunchFlow.confirm
    s._data = {"desc": desc, "budget": 50, "you_earn": 1, "num_jumpers": 10}
    return s


# --- the card is shown, and a clean task approves ---


async def test_green_task_shows_card_and_approves(api):
    user = FakeUser(41001)
    state = _at_confirm(user, "Open instagram.com/me and like the 3 most recent photos "
                              "until all 3 show a filled heart, in one session")
    q = FakeQuery(lf.CONFIRM, user)
    await lf.step_confirm(q, state, api)

    assert state._state == lf.LaunchFlow.clarify  # card is showing
    assert "understood your task" in q.message.last
    assert state._data["draft_id"]

    # approve → a real task is created via the existing launch path
    ap = FakeQuery(card_view.CARD_APPROVE, user, message=q.message)
    await lf.cb_card_approve(ap, state, api)
    assert "launched" in q.message.last.lower()
    assert state._state is None  # flow cleared


async def test_vague_task_blocks_then_edit_to_green_approves(api):
    user = FakeUser(41002)
    state = _at_confirm(user, "like my photos")
    q = FakeQuery(lf.CONFIRM, user)
    await lf.step_confirm(q, state, api)
    assert state._state == lf.LaunchFlow.clarify
    assert "❓" in q.message.last  # blocking questions present

    # approving while blocked is refused
    ap = FakeQuery(card_view.CARD_APPROVE, user, message=q.message)
    await lf.cb_card_approve(ap, state, api)
    assert "can't launch yet" in q.message.last.lower()

    # edit → reword to a fully-specified task → revise → green
    ed = FakeQuery(card_view.CARD_EDIT, user, message=q.message)
    await lf.cb_card_edit(ed, state)
    assert state._state == lf.LaunchFlow.clarify_edit
    full = FakeMessage("Open instagram.com/me and like the 3 most recent photos "
                       "until all 3 show a filled heart, in one session", user)
    await lf.step_clarify_edit(full, state, api)
    assert state._state == lf.LaunchFlow.clarify
    # now approve works
    ap2 = FakeQuery(card_view.CARD_APPROVE, user, message=full)
    await lf.cb_card_approve(ap2, state, api)
    assert "launched" in full.last.lower()


async def test_typed_answer_resolves_a_question(api):
    user = FakeUser(41003)
    state = _at_confirm(user, "check my instagram page and like photos to give me a boost")
    q = FakeQuery(lf.CONFIRM, user)
    await lf.step_confirm(q, state, api)
    assert state._state == lf.LaunchFlow.clarify

    # find an escape chip and answer it by text
    chips = state._data["chips"]
    esc_idx = next(i for i, c in enumerate(chips) if c["kind"] == "escape")
    ans = FakeQuery(f"{card_view.CARD_ANSWER}{esc_idx}", user, message=q.message)
    await lf.cb_card_answer(ans, state)
    assert state._state == lf.LaunchFlow.clarify_answer

    await lf.step_clarify_answer(FakeMessage("instagram.com/me", user), state, api)
    assert state._state == lf.LaunchFlow.clarify  # back to the card


async def test_cancel_abandons(api):
    user = FakeUser(41004)
    state = _at_confirm(user, "like my photos")
    q = FakeQuery(lf.CONFIRM, user)
    await lf.step_confirm(q, state, api)
    cx = FakeQuery(card_view.CARD_CANCEL, user, message=q.message)
    await lf.cb_card_cancel(cx, state, api)
    assert "cancelled" in q.message.last.lower()
    assert state._state is None


async def test_capability_off_keeps_direct_path(api, monkeypatch):
    monkeypatch.setattr(settings, "CLARIFIER_BACKEND", "off")
    user = FakeUser(41005)
    state = _at_confirm(user, "anything at all here")
    q = FakeQuery(lf.CONFIRM, user)
    await lf.step_confirm(q, state, api)
    # no card — went straight to a launched task (today's behavior)
    assert state._state is None
    assert "launched" in q.message.last.lower()


# --- the pure renderer ---


def test_render_card_maps_zones_to_buttons():
    card = {
        "archetype": "clarify", "header": "🧠 Here's how I understood your task",
        "restatement": [{"kind": "addition", "slot": "actions", "text": "Do: like 3 photos"}],
        "items": [{"entry_code": "CJ-I2", "severity": "clarify", "blocking": True,
                   "text": "Which page?", "rationale": None,
                   "chips": [{"kind": "escape", "entry_code": "CJ-I2",
                              "label": "type it →", "value": None}]}],
        "warnings": ["platform rules…"], "freeze_notice": "🔒 locked once started",
        "preview_line": "👥 fewer than 10", "cta_locked": True,
    }
    text, kb, chips = card_view.render_card(card)
    assert "understood your task" in text and "Which page?" in text
    assert "🔒" in text and "👥" in text
    # cta locked → no approve button; escape chip → an answer button; cancel always
    flat = [b.callback_data for row in kb.inline_keyboard for b in row]
    assert card_view.CARD_APPROVE not in flat
    assert any(c.startswith(card_view.CARD_ANSWER) for c in flat)
    assert card_view.CARD_CANCEL in flat
    assert len(chips) == 1


def test_render_card_folds_resolved_answer_with_edit_buttons():
    """A resolved slot folds into the restatement with a ✓ and a server-emitted
    change/revert affordance; the diff's chips become real buttons that resolve
    by index alongside the open questions' chips (the fold-in editability)."""
    card = {
        "archetype": "clarify", "header": "🧠 understood",
        "restatement": [
            {"kind": "addition", "slot": "target", "text": "On: instagram.com/me",
             "value": "instagram.com/me", "resolved": True, "source": "launcher",
             "resolution_kind": "typed-answer", "chips": [
                 {"kind": "escape", "entry_code": "CJ-I2", "label": "✏️ change On", "value": None},
                 {"kind": "revert", "entry_code": "CJ-I2", "label": "↺ revert On", "value": None}]},
            {"kind": "addition", "slot": "actions", "text": "Do: like 3 photos"},  # llm, no chips
        ],
        "items": [{"entry_code": "CJ-I4", "severity": "clarify", "blocking": True,
                   "text": "Until when?", "rationale": None,
                   "chips": [{"kind": "escape", "entry_code": "CJ-I4",
                              "label": "type it →", "value": None}]}],
        "warnings": [], "freeze_notice": None, "preview_line": None, "cta_locked": True,
    }
    text, kb, chips = card_view.render_card(card)
    assert "✓ On: instagram.com/me" in text  # folded with a check mark
    assert "➕ Do: like 3 photos" in text  # an llm slot keeps its addition mark
    # the fold's change (→ answer/escape) and revert (→ resolve) become buttons
    assert chips[0]["kind"] == "escape" and chips[1]["kind"] == "revert"
    assert chips[2]["kind"] == "escape"  # the open question's escape, after the fold's
    flat = [b.callback_data for row in kb.inline_keyboard for b in row]
    assert f"{card_view.CARD_ANSWER}0" in flat   # ✏️ change On
    assert f"{card_view.CARD_RESOLVE}1" in flat   # ↺ revert On
    assert f"{card_view.CARD_ANSWER}2" in flat   # type it → (CJ-I4)
