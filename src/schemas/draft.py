# filepath: src/schemas/draft.py

"""HTTP API models for the task-draft resource (BOM §6).

Distinct from schemas/clarifier.py (the LLM/card wire contracts): these are
the request/response shapes for the draft lifecycle endpoints. The draft body
IS a TaskCreate — the field-backed rules (budget covers payouts, slot counts)
still validate up front; the clarifier handles only the free-text `desc`.
"""

from typing import Literal

from pydantic import BaseModel, Field

from schemas.clarifier import CardPayload


class CapabilityRead(BaseModel):
    """Clients read this to decide whether to use the draft flow at all.
    When disabled, clients fall back to today's direct POST /tasks."""

    clarifier_enabled: bool
    backend: str  # off | mock | real


class DraftRead(BaseModel):
    """A draft's current state + the card to render (catalog §5.4)."""

    id: int
    status: str  # clarifying | awaiting_approval | held | declined | abandoned | launched
    archetype: str | None
    card: CardPayload | None
    capability: bool  # clarifier enabled (else the client should use direct launch)
    blocking_remaining: list[str] = Field(default_factory=list)  # entry codes still open
    task_id: int | None = None  # set once approved → launched


class ResolutionCreate(BaseModel):
    """One Launcher resolution of a card item (catalog §2.6 resolution field)."""

    entry_code: str
    kind: Literal["accepted-chip", "typed-answer", "stet", "override", "revert"]
    value: dict | list | str | None = None


class HoldResolution(BaseModel):
    """An operator's decision on a held (CJ-K3-uncertain) draft."""

    decision: Literal["approve", "decline"]
    note: str | None = None
