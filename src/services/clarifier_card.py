# filepath: src/services/clarifier_card.py

"""Card composition (BOM §5) — the deterministic RunResult -> CardPayload
renderer. NO LLM: the LLM already ran in the backend; this only ARRANGES its
output into the zones a client draws (catalog §5.2). Same input -> same card,
because the card-as-shown is the persisted consent record (catalog §5.4).

Zones, fixed order (§5.2): header · restatement (diff) · blocking items
(chips) · warnings · freeze notice · preview line · (action row = client).
Five archetypes route rendering (§5.1); the engine already chose the
archetype, this draws it.
"""

import re

from config import settings
from schemas.clarifier import (
    CardChip,
    CardDiff,
    CardItem,
    CardPayload,
    EffectiveSlots,
    EntryResult,
    RunResult,
)
from services import clarifier_registry as registry

_FREEZE = (
    "🔒 Once a Jumper starts, the actions and the proof are locked — later "
    "edits create a new task version."
)
_HEADERS = {
    "green": "🧠 Here's how I understood your task",
    "clarify": "🧠 Here's how I understood your task — fix anything I got wrong",
    "transform": "🧠 This looks like more than one job",
    "decline_repair": "🚫 Can't launch as written",
    "decline": "🚫 Can't launch",
    "hold": "🕓 This one needs a quick human review",
}
# normal-form slot -> (detection code, label) in render order
_SLOT_LINES = [
    ("actions", "CJ-I3", "Do"),
    ("target", "CJ-I2", "On"),
    ("end_state", "CJ-I4", "Until"),
    ("bound", "CJ-I6", "Within"),
]
_APPROVABLE = ("green", "clarify", "transform")


def _strip_placeholders(text: str, **subs: str) -> str:
    """Fill ⟨key⟩ from subs; drop any that remain (no template gibberish to
    the user). Keys are the placeholder's inner words, e.g. 'platform'."""
    def repl(m: re.Match) -> str:
        return subs.get(m.group(1).strip(), "")
    out = re.sub(r"⟨([^⟩]*)⟩", repl, text)
    out = re.sub(r"['\"]\s*['\"]", "", out)  # drop empty quotes left by a removed slot
    out = re.sub(r"'\s+'", "", out)
    return re.sub(r"\s{2,}", " ", out).replace(" .", ".").replace(" ,", ",").strip()


def _by_code(rr: RunResult) -> dict[str, EntryResult]:
    return {r.code: r for r in rr.results}


def _fired(r: EntryResult | None) -> bool:
    return r is not None and r.result in ("fired", "uncertain")


# --- zones ------------------------------------------------------------------


def _fold_chips(code: str, label: str) -> list[CardChip]:
    """The mandatory editability on a folded answer (the fold-in tax): re-open
    to change, or revert to the AI's suggestion. Without these a mis-tap would
    be unfixable. The slot label rides on the chip text so a multi-fold card
    stays unambiguous (the clients lay buttons out apart from the line)."""
    return [
        CardChip(kind="escape", entry_code=code, label=f"✏️ change {label}"),
        CardChip(kind="revert", entry_code=code, label=f"↺ revert {label}"),
    ]


def _restatement(rr: RunResult, slots: EffectiveSlots) -> list[CardDiff]:
    """The task in normal form, slot by slot, diff-marked, reading the EFFECTIVE
    slots: a Launcher-answered slot folds in as a ✓ line (resolved, editable);
    an LLM-filled slot is an addition; a user-given slot unchanged; an empty-
    but-needed slot a ❓ marker. A goal inference is a replacement."""
    res = _by_code(rr)
    diffs: list[CardDiff] = []

    goal = slots.goal
    goal_r = res.get("CJ-I1")
    if goal.value:
        if goal.source == "launcher":
            diffs.append(CardDiff(
                kind="addition", slot="goal", value=goal.value, resolved=True,
                source="launcher", resolution_kind=goal.kind,
                text=f"goal: {goal.value}", chips=_fold_chips("CJ-I1", "goal")))
        elif _fired(goal_r):
            diffs.append(CardDiff(
                kind="replacement", slot="goal", value=goal.value,
                text=f"goal I read: {goal.value}",
                original=goal_r.evidence or "your text"))

    for slot, code, label in _SLOT_LINES:
        sv = getattr(slots, slot)
        raw = sv.value  # structured: a list for actions, a str otherwise
        display = "; ".join(raw) if (slot == "actions" and raw) else raw
        r = res.get(code)
        if display:
            if sv.source == "launcher":  # the folded answer (✓ + editable)
                diffs.append(CardDiff(
                    kind="addition", slot=slot, value=raw, resolved=True,
                    source="launcher", resolution_kind=sv.kind,
                    text=f"{label}: {display}", chips=_fold_chips(code, label)))
            else:
                diffs.append(CardDiff(
                    kind="addition" if _fired(r) else "unchanged",
                    slot=slot, value=raw, source="llm",
                    text=f"{label}: {display}"))
        elif _fired(r):  # needed but empty -> a pending question marker
            diffs.append(CardDiff(kind="addition", slot=slot,
                                  text=f"{label}: ❓ (see question below)"))
    return diffs


_QUESTION_CHIP_BUILDERS = {
    # entries whose proposal offers tap-options beyond the free-text escape
    "CJ-I4": lambda r: [
        CardChip(kind="select", entry_code="CJ-I4", label=s, value=s)
        for s in (r.proposed_value or [])[:3]
    ] if isinstance(r.proposed_value, list) else [],
    "CJ-I5": lambda r: (
        [CardChip(kind="action", entry_code="CJ-I5",
                  label=f"Add filter: {r.proposed_value['filter']}",
                  value=r.proposed_value)]
        if isinstance(r.proposed_value, dict) and r.proposed_value.get("filter") else []
    ),
}


def _question_item(code: str, r: EntryResult) -> CardItem:
    entry = registry.lookup(code)
    text = _strip_placeholders((entry.templates.get("question") if entry else "") or
                               "Can you clarify this?")
    chips = list(_QUESTION_CHIP_BUILDERS.get(code, lambda _r: [])(r))
    chips.append(CardChip(kind="escape", entry_code=code, label="type it →"))
    return CardItem(entry_code=code, severity="clarify", blocking=True,
                    text=text, chips=chips[:4])


def _transform_item(rr: RunResult) -> CardItem | None:
    """The CJ-I7 split lead: the separate task drafts + choice chips."""
    r = _by_code(rr).get("CJ-I7")
    if not (_fired(r) and isinstance(r.proposed_value, dict)):
        return None
    splits = r.proposed_value.get("splits", [])
    keep_ok = r.proposed_value.get("keep_as_one", False)
    text = "These look like separate jobs:\n" + "\n".join(
        f"  {i+1}. {s}" for i, s in enumerate(splits))
    chips = [CardChip(kind="action", entry_code="CJ-I7", label="🚀 Launch all",
                      value={"splits": splits})]
    for i in range(len(splits)):
        chips.append(CardChip(kind="select", entry_code="CJ-I7",
                              label=f"Just {i+1}", value={"only": i}))
    if keep_ok:
        chips.append(CardChip(kind="override", entry_code="CJ-I7",
                              label="Keep as one", value={"keep_as_one": True}))
    return CardItem(entry_code="CJ-I7", severity="clarify", blocking=True,
                    text=text, rationale="One job per task keeps every Jumper's "
                    "work identical and verifiable.", chips=chips[:4])


def _decline_item(rr: RunResult) -> CardItem | None:
    """The dominant fired gate: its decline text + (repair preview when one)."""
    res = _by_code(rr)
    for code in ("CJ-K1", "CJ-K2", "CJ-K3", "CJ-K4"):
        r = res.get(code)
        if r is not None and r.result == "fired":
            entry = registry.lookup(code)
            text = _strip_placeholders((entry.templates.get("decline") if entry else "")
                                       or "This can't launch.")
            chips: list[CardChip] = []
            if isinstance(r.proposed_value, dict) and r.proposed_value.get("repair"):
                text += f"\n\nWithout that, it works: {r.proposed_value['repair']}"
                chips.append(CardChip(kind="action", entry_code=code,
                                      label="🚀 Launch the reduced version",
                                      value={"repair": r.proposed_value["repair"]}))
            return CardItem(entry_code=code, severity="gate", blocking=True,
                            text=text, chips=chips)
    return None


def _warnings(rr: RunResult) -> list[str]:
    res = _by_code(rr)
    out: list[str] = []
    for entry in registry.entries_for_class("composition") + \
            registry.entries_for_class("channel"):
        r = res.get(entry.code)
        if r is not None and r.result == "fired" and entry.severity == registry.WARN:
            note = entry.templates.get("warn_note", "")
            platform = ""
            if isinstance(r.proposed_value, dict):
                platform = r.proposed_value.get("platform", "")
            out.append(_strip_placeholders(note, platform=platform or "the platform"))
    return out


# --- the renderer -----------------------------------------------------------


def build_card(
    rr: RunResult, *, slots: EffectiveSlots,
    resolved: set[str] | None = None, preview_line: str | None = None,
) -> CardPayload:
    """RunResult -> the card a client draws. Deterministic; no LLM.

    `slots` is REQUIRED and is the read-contract view (the AI's slots + the
    Launcher's answers overlaid). There is deliberately no fallback to the raw
    `rr.slots`: rendering MUST go through `services.clarifier.effective_slots`
    (use `build_live_card(run)` for a run, or pass `EffectiveSlots.from_llm(...)`
    for the genuine no-resolution case). That makes the slot read-path singular
    — the renderer cannot silently draw an un-merged value (the evil-twin kill).

    `resolved` is the set of codes the Launcher has answered. A resolved blocking
    question folds into the restatement and leaves the question list, so the CTA
    unlocks exactly when nothing blocking remains."""
    if resolved is None:
        resolved = set()
    archetype = rr.archetype
    items: list[CardItem] = []

    if archetype in ("decline", "decline_repair"):
        lead = _decline_item(rr)
        if lead:
            items.append(lead)
    elif archetype == "hold":
        items.append(CardItem(
            entry_code="CJ-K3", severity="gate", blocking=True,
            text="A reviewer will take a quick look — usually shortly.", chips=[]))
    else:  # green / clarify / transform
        if archetype == "transform" and "CJ-I7" not in resolved:
            t = _transform_item(rr)
            if t:
                items.append(t)
        # blocking questions: fired clarify entries the Launcher hasn't answered
        # yet, with an empty slot, canon order, capped (catalog §5.2). A resolved
        # code folds out (into the restatement for slots; silently for choices).
        res = _by_code(rr)
        questions: list[CardItem] = []
        for entry in registry.entries_for_class("instance"):
            if entry.code == "CJ-I7" or entry.code in resolved:
                continue  # transform lead / already answered (folded)
            r = res.get(entry.code)
            # CJ-I1 (goal) is mapped too: an AI-inferred goal is surfaced as a
            # restatement line, not asked — goal is non-binding context, so a
            # filled goal must not gate launch. Only a genuinely empty goal asks.
            slot = {"CJ-I1": "goal", "CJ-I2": "target", "CJ-I3": "actions",
                    "CJ-I4": "end_state", "CJ-I6": "bound"}.get(entry.code)
            slot_empty = not (slot and getattr(slots, slot).value)
            if _fired(r) and slot_empty:
                questions.append(_question_item(entry.code, r))
        # Collapse to ONE catch-all question when the AI couldn't parse the task
        # (CJ-X3 fired — the engine already suppressed the per-slot questions) OR
        # when there are simply too many gaps (> cap). Either way, an unanswered
        # catch-all blocks launch; an answered one clears it (catalog §5.2).
        cap = settings.CLARIFIER_QUESTION_CAP
        if _fired(res.get("CJ-X3")) or len(questions) > cap:
            questions = [] if "CJ-X3" in resolved else [CardItem(
                entry_code="CJ-X3", severity="clarify", blocking=True,
                text="Tell me in a sentence or two: what should each Jumper DO, "
                     "WHERE, and what should be VISIBLE on their screen when done?",
                chips=[CardChip(kind="escape", entry_code="CJ-X3", label="type it →")])]
        items.extend(questions)

    blocking = any(i.blocking for i in items)
    return CardPayload(
        catalog_version=rr.catalog_version,
        archetype=archetype,
        header=_HEADERS.get(archetype, "Your task"),
        restatement=_restatement(rr, slots) if archetype in _APPROVABLE else [],
        items=items,
        warnings=_warnings(rr) if archetype in _APPROVABLE else [],
        freeze_notice=_FREEZE if archetype in _APPROVABLE else None,
        preview_line=preview_line,
        cta_locked=blocking or archetype not in ("green", "clarify", "transform"),
    )
