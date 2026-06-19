# filepath: src/services/proofs.py

"""Proof capture (route R4 + the proof-capture finding): read the recording the
self-hosted Telegram gateway delivered, store it, and flip the Jump to submitted.

The bot forwards only a file REFERENCE — the gateway's local path on the shared
volume (route R5). The backend reads the bytes here; the bot never handles them
(the control-plane/data-plane split). The path is validated to be inside the
configured gateway dir before any read.
"""

import hashlib
import os

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from config import settings
from db.base import utcnow
from db.models import Jump, JumpStatus, Task, User
from db.models.proof import POSTGRES_BYTEA, Proof
from services import blobstore


def _read_from_shared_volume(file_path: str) -> bytes:
    """Read the gateway-downloaded file from the shared volume (route R5), with a
    path-traversal guard. In --local mode the gateway wrote it under
    TG_BOT_API_FILE_DIR; the backend mounts the same path read-only.
    """
    base = settings.TG_BOT_API_FILE_DIR
    if not base:
        raise HTTPException(
            status.HTTP_503_SERVICE_UNAVAILABLE,
            "Proof ingest is not configured (the gateway file dir is unset).",
        )
    base_real = os.path.realpath(base)
    real = os.path.realpath(file_path)
    # Path-traversal guard: the reference must resolve inside the gateway dir.
    if real != base_real and not real.startswith(base_real + os.sep):
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST, "File path is outside the gateway directory"
        )
    if not os.path.isfile(real):
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Recording not found on the shared volume")

    size = os.path.getsize(real)
    cap = settings.TG_FILE_LIMIT_MB * 1024 * 1024
    if size > cap:
        size_mb = round(size / 1048576, 1)
        raise HTTPException(
            status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            f"Recording is {size_mb}MB; the limit is {settings.TG_FILE_LIMIT_MB}MB",
        )
    with open(real, "rb") as fh:
        return fh.read()


def submit_proof(
    db: Session,
    task: Task,
    jumper: User,
    *,
    file_path: str,
    mime_type: str | None = None,
) -> Jump:
    """Ingest the recording for the jumper's ACTIVE jump on this task, store it,
    and flip the jump to SUBMITTED. A row-lock serializes concurrent submits.
    """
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

    data = _read_from_shared_volume(file_path)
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
