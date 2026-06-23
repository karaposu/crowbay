# filepath: src/schemas/verification.py

from pydantic import BaseModel, Field


class ProofUploadIn(BaseModel):
    """A proof upload reference: the bot forwards the gateway's shared-volume path
    (the bot never sends bytes). proof_type is a seeded ProofType.proof_name."""

    proof_type: str = Field(min_length=1, max_length=100)
    file_path: str = Field(min_length=1, max_length=4096)
    mime_type: str | None = Field(default=None, max_length=128)
    file_size: int | None = Field(default=None, ge=0)  # hint; backend re-checks on disk


class VerifyIn(BaseModel):
    """R3 — an operator's manual extraction. `attributes` is keyed by attributes.py
    FIELD_* constants (birth_date / gender / location_country / location_city / ...),
    so a matching field_name mismatch is impossible. `identity_confirmed` is the
    operator's manual face-match verdict (selfie ↔ ID) → grants basic_identity."""

    attributes: dict[str, str] = Field(default_factory=dict)
    identity_confirmed: bool = False


class RejectIn(BaseModel):
    reason: str = Field(min_length=1, max_length=500)


class FlagIn(BaseModel):
    """Flag a user's pending proofs for a SECOND review — a non-terminal hold
    (escalate, don't decide). Same shape as RejectIn but a distinct, reversible
    disposition (unflag returns the proofs to the queue)."""

    reason: str = Field(min_length=1, max_length=500)
