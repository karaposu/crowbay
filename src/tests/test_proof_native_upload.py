"""Native byte-upload proof ingest — the launchable-MVP first-pilot file-flow.

When no self-hosted gateway is configured, the bot downloads the recording via
Telegram's Bot API (<= TG_FILE_LIMIT_MB) and POSTs the BYTES to
POST /tasks/{id}/submit-proof/upload. These cover the BACKEND half (endpoint +
proofs.submit_proof_bytes); the bot's download step is exercised live, not here.
"""

from config import settings
from db.models import JumpStatus
from db.models.proof import Proof, ProofBlob


def _active_jump(client, register):
    """A launcher posts a task (unfunded — SETTLEMENT_BACKEND off), a jumper claims
    it. Returns (jumper headers, task_id, jump_id) with the jump ACTIVE."""
    launcher_h, _ = register("nbu-launch@example.com")
    jumper_h, _ = register("nbu-jump@example.com")
    r = client.post(
        "/tasks", headers=launcher_h,
        json={"desc": "record a clip", "total_budget": 10, "you_earn": 10, "num_jumpers": 1},
    )
    assert r.status_code == 201, r.text
    tid = r.json()["id"]
    r = client.post(f"/tasks/{tid}/jump", headers=jumper_h)
    assert r.status_code == 201, r.text
    return jumper_h, tid, r.json()["id"]


def test_native_upload_stores_bytes_and_submits(client, register, db_session, monkeypatch):
    monkeypatch.setattr(settings, "SETTLEMENT_BACKEND", "off")
    jumper_h, tid, jid = _active_jump(client, register)

    blob = b"\x00\x01FAKE-mp4-recording-bytes\xff\xfe" * 8
    r = client.post(
        f"/tasks/{tid}/submit-proof/upload", headers=jumper_h,
        files={"file": ("rec.mp4", blob, "video/mp4")},
    )
    assert r.status_code == 200, r.text
    assert r.json()["status"] == JumpStatus.SUBMITTED.value

    db_session.commit()  # release the read snapshot so the query sees the API commit
    proof = db_session.query(Proof).filter_by(jump_id=jid).one()
    assert proof.byte_size == len(blob)
    assert proof.mime_type == "video/mp4"
    blobrow = db_session.query(ProofBlob).filter_by(id=proof.locator).one()
    assert bytes(blobrow.data) == blob  # the exact bytes round-tripped, stored plain


def test_native_upload_rejects_empty(client, register, monkeypatch):
    monkeypatch.setattr(settings, "SETTLEMENT_BACKEND", "off")
    jumper_h, tid, _ = _active_jump(client, register)
    r = client.post(
        f"/tasks/{tid}/submit-proof/upload", headers=jumper_h,
        files={"file": ("rec.mp4", b"", "video/mp4")},
    )
    assert r.status_code == 400, r.text


def test_native_upload_rejects_oversize(client, register, monkeypatch):
    monkeypatch.setattr(settings, "SETTLEMENT_BACKEND", "off")
    monkeypatch.setattr(settings, "TG_FILE_LIMIT_MB", 0)  # any non-empty body exceeds
    jumper_h, tid, _ = _active_jump(client, register)
    r = client.post(
        f"/tasks/{tid}/submit-proof/upload", headers=jumper_h,
        files={"file": ("rec.mp4", b"abc", "video/mp4")},
    )
    assert r.status_code == 413, r.text
