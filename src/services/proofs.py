# filepath: src/services/proofs.py

"""Proof capture (route R4 + the proof-capture finding): ingest a jump's screen
recording, store it, and flip the Jump to SUBMITTED.

Two ingest paths, chosen by deployment config (see bot/flows/submit.py):

  • GATEWAY (TELEGRAM_API_BASE set) — the bot forwards only a file REFERENCE (the
    self-hosted gateway's local path on the shared volume, route R5); the backend
    reads the bytes here via read_from_shared_volume. The bot never handles the
    bytes (the control-plane/data-plane split). Best for large files.

  • NATIVE (no gateway) — the bot downloads the recording via Telegram's normal
    Bot API (bounded by TG_FILE_LIMIT_MB, ~20 MB) and uploads the BYTES directly;
    submit_proof_bytes stores them with no shared volume. The launchable-MVP
    first-pilot path: runs from a laptop, no gateway to stand up.

Both paths share _locked_active_jump (the concurrency guard) + _persist_recording
(store the bytes + flip the jump), so they store identically.
"""

import hashlib

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from config import settings
from db.base import utcnow
from db.models import Jump, JumpStatus, Task, User
from db.models.proof import POSTGRES_BYTEA, Proof
from services import blobstore
from services.gateway_files import read_from_shared_volume


def _locked_active_jump(db: Session, task: Task, jumper: User) -> Jump:
    """The jumper's ACTIVE jump on this task, row-locked to serialize concurrent
    submits. 404 if they never jumped; 409 if the jump isn't ACTIVE."""
    jump = (
        db.query(Jump)
        .filter(Jump.task_id == task.id, Jump.jumper_id == jumper.id)
        .with_for_update()
        .first()
    )
    if jump is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "You have not jumped on this task")
    if jump.status != JumpStatus.ACTIVE.value:
        raise HTTPException(
            status.HTTP_409_CONFLICT, f"Cannot submit proof for a {jump.status} jump"
        )
    return jump


def _persist_recording(
    db: Session, jump: Jump, task: Task, *, data: bytes, mime_type: str | None
) -> Jump:
    """Store the recording bytes, attach a Proof row, flip the jump to SUBMITTED."""
    locator = blobstore.write(db, data, backend=POSTGRES_BYTEA)
    proof = Proof(
        jump_id=jump.id,
        task_id=task.id,
        storage_backend=POSTGRES_BYTEA,
        locator=locator,
        content_hash=hashlib.sha256(data).hexdigest(),
        byte_size=len(data),
        mime_type=mime_type,
        captured_at=utcnow(),
    )
    db.add(proof)
    jump.status = JumpStatus.SUBMITTED.value
    jump.submitted_at = utcnow()
    db.flush()
    return jump


def submit_proof(
    db: Session,
    task: Task,
    jumper: User,
    *,
    file_path: str,
    mime_type: str | None = None,
) -> Jump:
    """GATEWAY ingest: read the recording from the shared volume, then store it.
    The path is validated to be inside the configured gateway dir before any read.
    """
    jump = _locked_active_jump(db, task, jumper)
    data = read_from_shared_volume(
        file_path, max_bytes=settings.TG_FILE_LIMIT_MB * 1024 * 1024, what="recording"
    )
    return _persist_recording(db, jump, task, data=data, mime_type=mime_type)


def submit_proof_bytes(
    db: Session,
    task: Task,
    jumper: User,
    *,
    data: bytes,
    mime_type: str | None = None,
) -> Jump:
    """NATIVE ingest: the bot already downloaded the recording (bounded by the
    Telegram cap) and posted the BYTES — store them directly, no gateway. The
    size is re-checked server-side (the bot's check is advisory)."""
    if not data:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "empty recording")
    max_bytes = settings.TG_FILE_LIMIT_MB * 1024 * 1024
    if len(data) > max_bytes:
        raise HTTPException(
            status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            f"recording is {len(data)} bytes; the limit is {settings.TG_FILE_LIMIT_MB} MB",
        )
    jump = _locked_active_jump(db, task, jumper)
    return _persist_recording(db, jump, task, data=data, mime_type=mime_type)
