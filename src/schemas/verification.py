# filepath: src/schemas/verification.py

from pydantic import BaseModel, Field


class ProofUploadIn(BaseModel):
    """A proof upload reference: the bot forwards the gateway's shared-volume path
    (the bot never sends bytes). proof_type is a seeded ProofType.proof_name."""

    proof_type: str = Field(min_length=1, max_length=100)
    file_path: str = Field(min_length=1, max_length=4096)
    mime_type: str | None = Field(default=None, max_length=128)
    file_size: int | None = Field(default=None, ge=0)  # hint; backend re-checks on disk
