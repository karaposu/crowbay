# filepath: src/schemas/clarifier.py

"""Clarifier wire contracts (BOM §2).

Three boundaries, three shapes:
- LLMOutput   — what any backend (mock or real) must return (catalog §2.4).
- RunResult   — engine -> card composition, internal (catalog §2.3 routing).
- CardPayload — the consent-bearing card the API composes and BOTH clients
                render verbatim; persisted as-shown on the run (catalog §5).

Versioning: every shape carries catalog_version; detection results carry
entry_version — log rows are uninterpretable without them (catalog §2.6).
All marks/chips are platform-neutral semantics; clients map them to their
own widgets (no client markup in the payload).
"""

from typing import Literal

from pydantic import BaseModel, Field, model_validator

from schemas.task import TaskCreate

ResultValue = Literal["clear", "fired", "uncertain", "not-evaluated"]
Severity = Literal["gate", "clarify", "warn"]
Archetype = Literal[
    "green",  # all clear -> one-tap receipt
    "clarify",  # marked-up-draft card
    "transform",  # transform-lead card (e.g. the CJ-I7 split)
    "decline_repair",  # repairable gate -> decline + post-repair preview
    "decline",  # unrepairable gate -> renders alone
    "hold",  # CJ-K3 uncertain -> operator look; no card
]


class NormalizedSlots(BaseModel):
    """The task normal form's slots (meta-definition; catalog §2.1/§6).

    actions + end_state are the BINDING PAIR: immutable once a Jumper is
    active. goal is context, never binding. Copied onto tasks.normalized_slots
    at launch — the output contract matching/verification consume.
    """

    goal: str | None = None
    target: str | None = None
    actions: list[str] = Field(default_factory=list)
    end_state: str | None = None
    bound: str | None = None


SlotSource = Literal["llm", "launcher"]


class SlotView(BaseModel):
    """One normal-form slot's EFFECTIVE value plus who chose it — the unit of
    the single slot read-path (`services.clarifier.effective_slots`).

    source="llm"      ⇒ the AI's value, unedited.
    source="launcher" ⇒ the Launcher accepted/typed/kept it (a resolved
                        question); `resolved` is True and the card folds it in
                        as a ✓ line, `kind` records HOW (the §2.6 resolution).
    """

    value: str | list[str] | None = None
    source: SlotSource = "llm"
    resolved: bool = False
    kind: str | None = None  # the resolution kind when source="launcher"


def _as_str(value: str | list[str] | None) -> str | None:
    if isinstance(value, list):
        return ", ".join(str(v) for v in value) or None
    return value


class EffectiveSlots(BaseModel):
    """The five normal-form slots as the read-contract sees them: the AI's
    originals with the Launcher's recorded answers overlaid (catalog §6 output
    contract). The card renderer, the blocking predicate, AND the approval-to-
    task copy all read ONLY through this — so no code path can bind an un-merged
    value (the "evil twin" is structurally impossible)."""

    goal: SlotView = Field(default_factory=SlotView)
    target: SlotView = Field(default_factory=SlotView)
    actions: SlotView = Field(default_factory=SlotView)
    end_state: SlotView = Field(default_factory=SlotView)
    bound: SlotView = Field(default_factory=SlotView)

    @classmethod
    def from_llm(cls, slots: "NormalizedSlots") -> "EffectiveSlots":
        """The no-resolution view: every slot is the AI's, source="llm"."""
        return cls(
            goal=SlotView(value=slots.goal),
            target=SlotView(value=slots.target),
            actions=SlotView(value=slots.actions),
            end_state=SlotView(value=slots.end_state),
            bound=SlotView(value=slots.bound),
        )

    def normalized(self) -> "NormalizedSlots":
        """Flatten back to plain slots for the task copy at approval. actions
        stays a list; the rest collapse to text."""
        actions = self.actions.value
        return NormalizedSlots(
            goal=_as_str(self.goal.value),
            target=_as_str(self.target.value),
            actions=(actions if isinstance(actions, list)
                     else [actions] if actions else []),
            end_state=_as_str(self.end_state.value),
            bound=_as_str(self.bound.value),
        )


class EntryResult(BaseModel):
    """One detection entry's judgment (LLM-emitted or code-executed)."""

    code: str
    result: ResultValue
    entry_version: int = 1
    # Why it fired — feeds the rationale line + the calibration log.
    evidence: str | None = None
    # Typed payload per the entry's response shape: a slot fill, candidate
    # end-states, split drafts, a cleaned-text proposal, ...
    proposed_value: dict | list | str | None = None


class LLMOutput(BaseModel):
    """What every clarifier backend returns from the single pass.

    No numeric confidence at v1 — the three-valued result IS the granularity
    (catalog §2.3). Backends never emit "not-evaluated" (runner-set only);
    the engine enforces this.
    """

    catalog_version: str
    results: list[EntryResult]
    slots: NormalizedSlots = Field(default_factory=NormalizedSlots)
    # The normal-form restatement draft ("[Do actions] on [target] until ...").
    restatement: str | None = None
    # ToS matrix v1 row (registry.TOS_CATEGORIES); logged on EVERY run —
    # clear rows included — as matrix-v2 evidence (ratified posture, T5).
    tos_category: str | None = None


class RunResult(BaseModel):
    """Engine output -> card composition input (internal, BOM §2).

    Suppression has already been applied: entries the runner suppressed carry
    result="not-evaluated" and MUST NOT render (catalog §2.5).
    """

    catalog_version: str
    backend: Literal["off", "mock", "real"]
    degraded: bool = False  # backend failure -> code-only run (visible fail-open)
    submission_hash: str
    results: list[EntryResult]
    slots: NormalizedSlots
    restatement: str | None = None
    tos_category: str | None = None
    worst_severity: Severity | None = None
    archetype: Archetype


# --- Card payload (catalog §5.2 zones; platform-neutral) ---

DiffKind = Literal["replacement", "addition", "unchanged"]
ChipKind = Literal[
    "confirm", "select", "keep_original", "override", "action", "escape",
    "revert",  # drop a folded launcher answer, fall back to the AI's suggestion
]


class CardChip(BaseModel):
    kind: ChipKind
    entry_code: str
    label: str
    value: dict | list | str | None = None


class CardDiff(BaseModel):
    """One restatement fragment. The Launcher's original must be
    reconstructible from the card alone (consent rule, catalog §5.2).

    The resolved-mark (`resolved` + `source` + `value` + `resolution_kind`) lets
    a client render a folded answer richly and machine-read it, without parsing
    `text`:
    - `resolved` True ⇒ a FOLDED launcher answer (✓): the answered question
      moved up into the draft.
    - `source` says who chose the value (llm | launcher).
    - `value` is the slot's structured value (str, or a list for actions),
      separate from the human `text` ("Do: …") so clients can lay it out.
    - `resolution_kind` records HOW a launcher answer was made (accepted-chip |
      typed-answer | stet | override) — the suggestion-mode distinction.
    - `chips` carry the mandatory "✏️ change / ↺ revert" affordance so a folded
      answer is never un-editable (the fold-in tax)."""

    kind: DiffKind
    slot: str  # which normal-form slot this fragment fills
    text: str
    value: str | list[str] | None = None  # the slot's structured value
    original: str | None = None  # required when kind="replacement"
    resolved: bool = False  # a folded launcher answer, editable via chips
    source: SlotSource = "llm"
    resolution_kind: str | None = None  # how a launcher answer was made (§2.6)
    chips: list[CardChip] = Field(default_factory=list)

    @model_validator(mode="after")
    def _replacement_carries_original(self) -> "CardDiff":
        if self.kind == "replacement" and not self.original:
            raise ValueError("replacement diffs must carry the Launcher's original text")
        return self


class CardItem(BaseModel):
    """One fired entry's card presence: question or proposal + chips."""

    entry_code: str
    severity: Severity
    blocking: bool  # counts against the question cap; locks the CTA
    text: str  # the question or proposal line
    rationale: str | None = None  # one line, Launcher-benefit phrasing
    chips: list[CardChip] = Field(default_factory=list)  # always incl. escape


class CardPayload(BaseModel):
    """The card as shown — persisted verbatim on the run (catalog §5.4)."""

    catalog_version: str
    archetype: Archetype
    header: str
    restatement: list[CardDiff] = Field(default_factory=list)
    items: list[CardItem] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)
    freeze_notice: str | None = None
    preview_line: str | None = None
    cta_locked: bool = True  # unlocks when all blocking items resolve


# --- Consensus snapshot -> TaskCreate (BOM §2) ---


def build_task_create(draft_payload: dict) -> TaskCreate:
    """Validate the draft's payload into the TaskCreate the existing
    launch service consumes (approval path, BOM §6).

    The payload IS TaskCreate-shaped (collected by the unchanged wizard);
    validation re-runs the code executors' field rules (budget coverage
    etc.). The normalized slots do NOT travel through TaskCreate — the
    approval service copies them onto tasks.normalized_slots (+
    clarifier_run_id) after creation, per the catalog §6 output contract.
    """
    return TaskCreate.model_validate(draft_payload)
