# filepath: src/db/models/proof.py

from sqlalchemy import (
    BigInteger,
    Column,
    DateTime,
    ForeignKey,
    Integer,
    LargeBinary,
    String,
)
from sqlalchemy.orm import relationship

from db.base import Base, utcnow

# Launch blob backend: the recording bytes live in the database (bytea on
# Postgres, BLOB on SQLite — via LargeBinary). The object-storage graduation is
# another backend behind the same locator indirection: a config flip, no model
# change (proof-capture finding).
POSTGRES_BYTEA = "postgres_bytea"


class Proof(Base):
    """Task-completion evidence for a Jump: the screen recording + its linkage.

    Distinct from user_proofs (identity KYC). The record is the durable truth;
    the recording bytes sit behind a storage_backend + locator indirection so
    their physical home is swappable. Write-once.
    """

    __tablename__ = "proofs"

    id = Column(Integer, primary_key=True)
    jump_id = Column(Integer, ForeignKey("jumps.id"), nullable=False, index=True)
    # Expected-outcome reference: the Task carries the clarifier consensus
    # snapshot (frozen at launch), reached via the jump's task.
    task_id = Column(Integer, ForeignKey("tasks.id"), nullable=False, index=True)
    storage_backend = Column(String(32), nullable=False, default=POSTGRES_BYTEA)
    locator = Column(String(64), nullable=False)  # opaque ref within the backend
    content_hash = Column(String(64), nullable=True)  # sha256 hex; storage-integrity
    byte_size = Column(BigInteger, nullable=False)
    mime_type = Column(String(128), nullable=True)
    captured_at = Column(DateTime(timezone=True), nullable=False, default=utcnow)

    jump = relationship("Jump")
    task = relationship("Task")

    def __repr__(self) -> str:
        return f"<Proof id={self.id} jump={self.jump_id} {self.byte_size}B>"


class ProofBlob(Base):
    """Recording bytes for the postgres_bytea backend. Separate from Proof so the
    record stays queryable without loading the blob; a Proof's locator is this
    row's id.
    """

    __tablename__ = "proof_blobs"

    id = Column(String(64), primary_key=True)  # the locator (uuid4 hex)
    data = Column(LargeBinary, nullable=False)
    created_at = Column(DateTime(timezone=True), nullable=False, default=utcnow)
