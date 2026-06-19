# filepath: src/services/proofs.py

"""Proof capture (route R4 + the proof-capture finding): read the recording the
self-hosted Telegram gateway delivered, store it, and flip the Jump to submitted.

The bot forwards only a file REFERENCE — the gateway's local path on the shared
volume (route R5). The backend reads the bytes here; the bot never handles them
(the control-plane/data-plane split). The path is validated to be inside the
configured gateway dir before any read.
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

    data = read_from_shared_volume(
        file_path, max_bytes=settings.TG_FILE_LIMIT_MB * 1024 * 1024, what="recording"
    )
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
