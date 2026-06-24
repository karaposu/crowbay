# filepath: src/bot/flows/card.py

"""Render a clarifier CardPayload as a Telegram message + inline keyboard.

The bot owns ZERO business logic: this only LAYS OUT the server-composed card
(the API already decided zones, diffs, chips, cta-lock). Chips become buttons
keyed by index into a flat list the caller stashes in FSM state — callback_data
stays tiny (`cl:rs:<i>`), and the real chip {entry_code, kind, value} is looked
up from state when tapped.
"""

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from i18n import t

CARD_APPROVE = "cl:ap"
CARD_CANCEL = "cl:cx"
CARD_EDIT = "cl:ed"
CARD_RESOLVE = "cl:rs:"  # + chip index
CARD_ANSWER = "cl:an:"   # + chip index (escape "type it →")

_DIFF_MARK = {"addition": "➕", "replacement": "✏️", "unchanged": "  "}


def render_card(card: dict) -> tuple[str, InlineKeyboardMarkup, list[dict]]:
    """(message text, keyboard, flat chip list). The chip list is indexed by the
    buttons' callback_data; stash it in state so taps can resolve. Chips ride on
    both restatement diffs (the folded answer's ✏️ change / ↺ revert) and items
    (the open questions); both register into the same flat list."""
    lines = [card["header"], ""]
    chips: list[dict] = []
    rows: list[list[InlineKeyboardButton]] = []

    def _button(chip: dict) -> InlineKeyboardButton:
        idx = len(chips)
        chips.append(chip)
        prefix = CARD_ANSWER if chip["kind"] == "escape" else CARD_RESOLVE
        return InlineKeyboardButton(text=chip["label"], callback_data=f"{prefix}{idx}")

    for diff in card.get("restatement", []):
        mark = "✓" if diff.get("resolved") else _DIFF_MARK.get(diff["kind"], "")
        lines.append(f"{mark} {diff['text']}")
        row = [_button(c) for c in diff.get("chips", [])]  # ✏️ change / ↺ revert
        if row:
            rows.append(row)
    if card.get("restatement"):
        lines.append("")

    for item in card.get("items", []):
        marker = "❓" if item.get("blocking") else "•"
        lines.append(f"{marker} {item['text']}")
        if item.get("rationale"):
            lines.append(f"   ℹ️ {item['rationale']}")
        row = [_button(c) for c in item.get("chips", [])]
        if row:
            rows.append(row)

    for w in card.get("warnings", []):
        lines.append(f"⚠️ {w}")
    if card.get("freeze_notice"):
        lines.append(card["freeze_notice"])
    if card.get("preview_line"):
        lines.append(card["preview_line"])

    # action row
    actions: list[InlineKeyboardButton] = []
    if not card.get("cta_locked") and card["archetype"] in ("green", "clarify", "transform"):
        actions.append(InlineKeyboardButton(text=t("CARD_LAUNCH_UNDERSTOOD"),
                                            callback_data=CARD_APPROVE))
    if card["archetype"] in ("green", "clarify", "transform", "decline_repair"):
        actions.append(InlineKeyboardButton(text=t("CARD_EDIT_BTN"), callback_data=CARD_EDIT))
    actions.append(InlineKeyboardButton(text=t("BTN_CANCEL"), callback_data=CARD_CANCEL))
    rows.append(actions)

    return "\n".join(lines), InlineKeyboardMarkup(inline_keyboard=rows), chips
