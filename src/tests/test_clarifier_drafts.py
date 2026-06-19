# filepath: src/tests/test_clarifier_drafts.py

"""Draft lifecycle endpoints (BOM §6) — the clarifier's HTTP surface, end to
end through the TestClient with the deterministic mock backend.

Covers: capability flag, create → clarify → resolve → approve, green fast-path,
decline, held + operator gate, idempotency, ownership, and that POST /tasks is
untouched.
"""

import pytest

from config import settings


@pytest.fixture(autouse=True)
def _mock_backend(monkeypatch):
    monkeypatch.setattr(settings, "CLARIFIER_BACKEND", "mock")
    monkeypatch.setattr(settings, "CLARIFIER_RUNS_PER_USER_PER_HOUR", 100000)
    monkeypatch.setattr(settings, "CLARIFIER_TOS_KILLED_ROWS", [])
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [])


def _task(desc, **over):
    return {"desc": desc, "total_budget": 50, "you_earn": 1, "num_jumpers": 10, **over}


def _me_id(client, headers) -> int:
    return client.get("/users/me", headers=headers).json()["id"]


# --- capability ---


def test_capability_reports_backend(client, register):
    headers, _ = register("cap@example.com")
    r = client.get("/tasks/drafts/capability", headers=headers)
    assert r.status_code == 200
    assert r.json() == {"clarifier_enabled": True, "backend": "mock"}


# --- create → clarify → resolve → approve ---


def test_clarify_then_resolve_then_approve(client, register):
    headers, _ = register("flow@example.com")

    # vague task -> clarify card, blocked
    r = client.post("/tasks/drafts",
                    json=_task("check my instagram page and like photos to give me a boost"),
                    headers=headers)
    assert r.status_code == 201, r.text
    d = r.json()
    assert d["status"] == "awaiting_approval"
    assert d["card"]["archetype"] == "clarify"
    assert d["blocking_remaining"]  # open questions
    assert d["card"]["cta_locked"] is True
    draft_id = d["id"]

    # approve is blocked until resolved
    assert client.post(f"/tasks/drafts/{draft_id}/approve", headers=headers).status_code == 409

    # resolve every open question (accept/typed)
    for code in list(d["blocking_remaining"]):
        rr = client.post(f"/tasks/drafts/{draft_id}/resolutions",
                         json={"entry_code": code, "kind": "typed-answer",
                               "value": "instagram.com/me"}, headers=headers)
        assert rr.status_code == 200
    refetched = client.get(f"/tasks/drafts/{draft_id}", headers=headers).json()
    assert refetched["blocking_remaining"] == []

    # now approve -> a real task is created via the existing launch path
    a = client.post(f"/tasks/drafts/{draft_id}/approve", headers=headers)
    assert a.status_code == 201, a.text
    task = a.json()
    assert task["id"] and task["status"] == "open"

    # the draft is now launched and points at the task
    fin = client.get(f"/tasks/drafts/{draft_id}", headers=headers).json()
    assert fin["status"] == "launched" and fin["task_id"] == task["id"]


def test_revise_clears_questions_and_unlocks(client, register):
    headers, _ = register("revise@example.com")
    draft_id = client.post("/tasks/drafts", json=_task("like my photos"),
                           headers=headers).json()["id"]
    # revise to a fully-specified task -> green, nothing blocking
    body = _task("Open instagram.com/me and like the 3 most recent photos "
                 "until all 3 show a filled heart, in one session")
    g = client.post(f"/tasks/drafts/{draft_id}/revise", json=body, headers=headers).json()
    assert g["card"]["archetype"] == "green"
    assert g["blocking_remaining"] == []
    assert client.post(f"/tasks/drafts/{draft_id}/approve", headers=headers).status_code == 201


# --- green fast path ---


def test_green_task_approves_immediately(client, register):
    headers, _ = register("green@example.com")
    body = _task("Open instagram.com/me and like the 3 most recent photos "
                 "until all 3 show a filled heart, in one session")
    d = client.post("/tasks/drafts", json=body, headers=headers).json()
    assert d["card"]["archetype"] == "green" and d["card"]["cta_locked"] is False
    assert client.post(f"/tasks/drafts/{d['id']}/approve", headers=headers).status_code == 201


# --- decline ---


def test_unverifiable_declines(client, register):
    headers, _ = register("decline@example.com")
    d = client.post("/tasks/drafts", json=_task("make my song famous"), headers=headers).json()
    assert d["status"] == "declined" and d["card"]["archetype"] == "decline"
    # can't approve a declined draft
    assert client.post(f"/tasks/drafts/{d['id']}/approve", headers=headers).status_code == 409


# --- held + operator gate ---


def test_hold_and_operator_resolution(client, register, monkeypatch):
    launcher_h, _ = register("launcher@example.com")
    operator_h, _ = register("operator@example.com")
    op_id = _me_id(client, operator_h)
    monkeypatch.setattr(settings, "OPERATOR_USER_IDS", [op_id])

    d = client.post("/tasks/drafts",
                    json=_task("like and share my campaign page pinned post"),
                    headers=launcher_h).json()
    assert d["status"] == "held" and d["card"]["archetype"] == "hold"
    draft_id = d["id"]

    # a non-operator (the launcher) cannot resolve the hold
    bad = client.post(f"/tasks/drafts/{draft_id}/hold-resolution",
                      json={"decision": "approve"}, headers=launcher_h)
    assert bad.status_code == 403

    # the operator approves it -> awaiting_approval
    ok = client.post(f"/tasks/drafts/{draft_id}/hold-resolution",
                     json={"decision": "approve"}, headers=operator_h)
    assert ok.status_code == 200 and ok.json()["status"] == "awaiting_approval"


# --- idempotency + ownership ---


def test_idempotency_key_dedupes(client, register):
    headers, _ = register("idem@example.com")
    h = {**headers, "Idempotency-Key": "abc-123"}
    a = client.post("/tasks/drafts", json=_task("like my photos on instagram.com/me"), headers=h)
    b = client.post("/tasks/drafts", json=_task("like my photos on instagram.com/me"), headers=h)
    assert a.json()["id"] == b.json()["id"]  # same draft, double-tap safe


def test_draft_is_owner_scoped(client, register):
    owner_h, _ = register("owner@example.com")
    other_h, _ = register("other@example.com")
    draft_id = client.post("/tasks/drafts", json=_task("like my photos"),
                           headers=owner_h).json()["id"]
    assert client.get(f"/tasks/drafts/{draft_id}", headers=other_h).status_code == 404


# --- the direct path is untouched ---


def test_direct_post_tasks_still_works(client, register):
    headers, _ = register("direct@example.com")
    r = client.post("/tasks", json=_task("anything at all"), headers=headers)
    assert r.status_code == 201  # POST /tasks bypasses the clarifier entirely
