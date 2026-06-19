# filepath: src/services/blobstore.py

"""Pluggable blob storage for proof recordings (proof-capture finding).

The Proof record holds a storage_backend + locator; the bytes live behind this
interface. Launch backend = postgres_bytea (bytes in the DB via ProofBlob). The
object-storage graduation is a new backend with the same interface — a config
flip, no model change.
"""

import uuid

from sqlalchemy.orm import Session

from db.models.proof import POSTGRES_BYTEA, ProofBlob
from db.models.verification import UserProofBlob
from services import crypto


class BlobError(Exception):
    """A blob could not be written or read, or its backend is unknown."""


def write(db: Session, data: bytes, *, backend: str = POSTGRES_BYTEA) -> str:
    """Store bytes; return an opaque locator."""
    if backend != POSTGRES_BYTEA:
        raise BlobError(f"unknown storage backend: {backend}")
    locator = uuid.uuid4().hex
    db.add(ProofBlob(id=locator, data=data))
    db.flush()
    return locator


def read(db: Session, locator: str, *, backend: str = POSTGRES_BYTEA) -> bytes:
    if backend != POSTGRES_BYTEA:
        raise BlobError(f"unknown storage backend: {backend}")
    blob = db.get(ProofBlob, locator)
    if blob is None:
        raise BlobError(f"blob not found: {locator}")
    return blob.data


def delete(db: Session, locator: str, *, backend: str = POSTGRES_BYTEA) -> None:
    """Remove the bytes (used later by the retention/erasure policy — proof-capture)."""
    if backend != POSTGRES_BYTEA:
        raise BlobError(f"unknown storage backend: {backend}")
    blob = db.get(ProofBlob, locator)
    if blob is not None:
        db.delete(blob)


# --- KYC proof bytes (encrypted at rest; Proof Uploading R1) -----------------
# A separate, ENCRYPTED, durable, deletable store for attribute-proof bytes (ID
# photos / selfies), distinct from the task-recording blobs above so KYC bytes
# carry their own encryption + retention policy (data-minimization). The bytes
# at rest are Fernet ciphertext; the backend is the decryption point.

ENCRYPTED_USER_PROOF = "encrypted_user_proof"  # the storage_backend label for KYC blobs


def store_proof_bytes(db: Session, plaintext: bytes) -> str:
    """Encrypt + store KYC proof bytes; return the opaque locator."""
    locator = uuid.uuid4().hex
    db.add(UserProofBlob(id=locator, data=crypto.encrypt(plaintext)))
    db.flush()
    return locator


def read_proof_bytes(db: Session, locator: str) -> bytes:
    """Read + decrypt KYC proof bytes (the operator-view / dashboard path)."""
    blob = db.get(UserProofBlob, locator)
    if blob is None:
        raise BlobError(f"proof blob not found: {locator}")
    return crypto.decrypt(blob.data)


def delete_proof_bytes(db: Session, locator: str) -> None:
    """Erase KYC proof bytes (retention / data-minimization). Idempotent."""
    blob = db.get(UserProofBlob, locator)
    if blob is not None:
        db.delete(blob)
        db.flush()  # issue the DELETE now so the bytes are gone, not just marked
