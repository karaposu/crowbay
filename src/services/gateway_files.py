# filepath: src/services/gateway_files.py

"""Read a file the self-hosted Telegram gateway delivered to the shared volume.

The gateway (Local Bot API Server, --local mode) downloads a file and getFile
returns a LOCAL path under TG_BOT_API_FILE_DIR; the backend reads the bytes from
that path on the shared volume (the bot never handles bytes). Shared by the task
proof-capture ingest (services/proofs.py) and the KYC verification-proof ingest
(services/verification.py). Path-traversal guarded; the size cap is per-caller
(big recordings vs the per-proof-type limits).
"""

import os

from fastapi import HTTPException, status

from config import settings


def read_from_shared_volume(file_path: str, *, max_bytes: int, what: str = "file") -> bytes:
    """Return the bytes of a gateway-delivered file, or raise an HTTPException
    (503 unconfigured / 400 path-traversal / 404 missing / 413 too large)."""
    base = settings.TG_BOT_API_FILE_DIR
    if not base:
        raise HTTPException(
            status.HTTP_503_SERVICE_UNAVAILABLE,
            "File ingest is not configured (the gateway file dir is unset).",
        )
    base_real = os.path.realpath(base)
    real = os.path.realpath(file_path)
    # Path-traversal guard: the reference must resolve inside the gateway dir.
    if real != base_real and not real.startswith(base_real + os.sep):
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST, "File path is outside the gateway directory"
        )
    if not os.path.isfile(real):
        raise HTTPException(
            status.HTTP_404_NOT_FOUND, f"{what.capitalize()} not found on the shared volume"
        )
    size = os.path.getsize(real)
    if size > max_bytes:
        size_mb = round(size / 1048576, 1)
        max_mb = round(max_bytes / 1048576, 1)
        raise HTTPException(
            status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            f"{what.capitalize()} is {size_mb}MB; the limit is {max_mb}MB",
        )
    with open(real, "rb") as fh:
        return fh.read()
