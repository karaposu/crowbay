# filepath: src/tests/test_proof_submit.py

"""Route R4 — the proof file path: the bot forwards a file REFERENCE, the backend
reads the bytes from the shared volume, stores them (bytea), and flips the Jump
to submitted. These exercise the backend ingest end-to-end (no Telegram needed):
a temp dir stands in for the gateway's shared volume.
"""

import hashlib

import pytest

from config import settings


def _launch_open(client, headers, num_jumpers=1):
    r = client.post(
        "/tasks",
        headers=headers,
        json={"desc": "open task", "total_budget": 5, "you_earn": 5, "num_jumpers": num_jumpers},
    )
    assert r.status_code == 201, r.text
    return r.json()["id"]


@pytest.fixture()
def gateway_dir(tmp_path, monkeypatch):
    """Point the proof ingest at a temp dir standing in for the shared volume."""
    monkeypatch.setattr(settings, "TG_BOT_API_FILE_DIR", str(tmp_path))
    return tmp_path


def _active_jump(client, register):
    launcher, _ = register("launcher@example.com")
    jumper, _ = register("jumper@example.com")
    tid = _launch_open(client, launcher)
    jump = client.post(f"/tasks/{tid}/jump", headers=jumper).json()
    assert jump["status"] == "active"
    return launcher, jumper, tid, jump


def test_submit_proof_stores_bytes_and_flips_jump(client, register, db_session, gateway_dir):
    _, jumper, tid, _ = _active_jump(client, register)

    payload_bytes = b"fake-screen-recording-bytes" * 10
    rec = gateway_dir / "videos" / "file_7.mp4"
    rec.parent.mkdir(parents=True, exist_ok=True)
    rec.write_bytes(payload_bytes)

    r = client.post(
        f"/tasks/{tid}/submit-proof",
        headers=jumper,
        json={"file_path": str(rec), "mime_type": "video/mp4"},
    )
    assert r.status_code == 200, r.text
    body = r.json()
    assert body["status"] == "submitted"
    assert body["submitted_at"] is not None

    from db.models import Proof
    from db.models.proof import ProofBlob

    proof = db_session.query(Proof).filter(Proof.jump_id == body["id"]).one()
    assert proof.task_id == tid
    assert proof.storage_backend == "postgres_bytea"
    assert proof.byte_size == len(payload_bytes)
    assert proof.content_hash == hashlib.sha256(payload_bytes).hexdigest()
    assert proof.mime_type == "video/mp4"

    # the bytes landed in the blob store, keyed by the proof's locator
    blob = db_session.get(ProofBlob, proof.locator)
    assert blob is not None
    assert bytes(blob.data) == payload_bytes


def test_audit_event_recorded(client, register, db_session, gateway_dir):
    _, jumper, tid, _ = _active_jump(client, register)
    rec = gateway_dir / "r.mp4"
    rec.write_bytes(b"x" * 64)
    client.post(f"/tasks/{tid}/submit-proof", headers=jumper, json={"file_path": str(rec)})

    from db.models import AuditEvent

    types = [e.event_type for e in db_session.query(AuditEvent).all()]
    assert "task.proof_submitted" in types


def test_path_traversal_outside_gateway_dir_rejected(client, register, gateway_dir, tmp_path):
    _, jumper, tid, _ = _active_jump(client, register)
    outside = tmp_path.parent / "escape.mp4"  # a sibling of the gateway dir
    outside.write_bytes(b"nope")
    r = client.post(f"/tasks/{tid}/submit-proof", headers=jumper, json={"file_path": str(outside)})
    assert r.status_code == 400


def test_missing_file_on_volume_404(client, register, gateway_dir):
    _, jumper, tid, _ = _active_jump(client, register)
    missing = gateway_dir / "ghost.mp4"
    r = client.post(f"/tasks/{tid}/submit-proof", headers=jumper, json={"file_path": str(missing)})
    assert r.status_code == 404


def test_double_submit_refused(client, register, gateway_dir):
    _, jumper, tid, _ = _active_jump(client, register)
    rec = gateway_dir / "r.mp4"
    rec.write_bytes(b"data")
    ok = client.post(f"/tasks/{tid}/submit-proof", headers=jumper, json={"file_path": str(rec)})
    assert ok.status_code == 200
    # the jump is now submitted, not active → a second submit is refused
    again = client.post(f"/tasks/{tid}/submit-proof", headers=jumper, json={"file_path": str(rec)})
    assert again.status_code == 409


def test_submit_without_a_jump_404(client, register, gateway_dir):
    launcher, _ = register("launcher@example.com")
    jumper, _ = register("jumper@example.com")
    tid = _launch_open(client, launcher)
    rec = gateway_dir / "r.mp4"
    rec.write_bytes(b"data")
    r = client.post(f"/tasks/{tid}/submit-proof", headers=jumper, json={"file_path": str(rec)})
    assert r.status_code == 404


def test_ingest_unconfigured_returns_503(client, register, monkeypatch):
    monkeypatch.setattr(settings, "TG_BOT_API_FILE_DIR", None)
    _, jumper, tid, _ = _active_jump(client, register)
    r = client.post(f"/tasks/{tid}/submit-proof", headers=jumper, json={"file_path": "/x.mp4"})
    assert r.status_code == 503
