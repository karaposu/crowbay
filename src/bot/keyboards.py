# filepath: src/bot/keyboards.py

"""Inline keyboard builders and callback-data constants.

Button labels are localized via the i18n accessor: the LanguageMiddleware has
already set the current language before any handler builds a keyboard, so
`t("BTN_…")` renders each label in the user's language."""

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from i18n import LANGUAGE_FLAGS, LANGUAGE_NAMES, LANGUAGES, t

# callback-data namespaces
MENU_LAUNCH = "menu:launch"
MENU_BROWSE = "menu:browse"
MENU_MY_TASKS = "menu:mytasks"
MENU_MY_JUMPS = "menu:myjumps"
MENU_PROFILE = "menu:profile"
MENU_HELP = "menu:help"
MENU_LANGUAGE = "menu:lang"
CANCEL = "flow:cancel"
LANG_PREFIX = "lang:"  # lang:en / lang:tr / lang:ru
GOT_IT = "onboard:gotit"  # the F2 explainer's advance-to-welcome button


def main_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=t("BTN_LAUNCH"), callback_data=MENU_LAUNCH)],
            [InlineKeyboardButton(text=t("BTN_BROWSE"), callback_data=MENU_BROWSE)],
            [
                InlineKeyboardButton(text=t("BTN_MY_TASKS"), callback_data=MENU_MY_TASKS),
                InlineKeyboardButton(text=t("BTN_MY_JUMPS"), callback_data=MENU_MY_JUMPS),
            ],
            [
                InlineKeyboardButton(text=t("BTN_PROFILE"), callback_data=MENU_PROFILE),
                InlineKeyboardButton(text=t("BTN_HELP"), callback_data=MENU_HELP),
            ],
            [InlineKeyboardButton(text=t("BTN_CHANGE_LANGUAGE"), callback_data=MENU_LANGUAGE)],
        ]
    )


def language_kb() -> InlineKeyboardMarkup:
    """The EN/TR/RU picker — each button shows its own flag + native name, so a
    user recognizes theirs before any language is chosen."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=f"{LANGUAGE_FLAGS[code]} {LANGUAGE_NAMES[code]}",
                    callback_data=f"{LANG_PREFIX}{code}",
                )
            ]
            for code in LANGUAGES
        ]
    )


def got_it_kb() -> InlineKeyboardMarkup:
    """The single 'Got it — let's go' button under the F2 explainer."""
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text=t("BTN_GOT_IT"), callback_data=GOT_IT)]]
    )


def cancel_row() -> list[InlineKeyboardButton]:
    return [InlineKeyboardButton(text=t("BTN_CANCEL"), callback_data=CANCEL)]


def cancel_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[cancel_row()])


def options_kb(options: list[tuple[str, str]], with_cancel: bool = True) -> InlineKeyboardMarkup:
    """One button per (label, callback_data) row, plus a Cancel row. Callers
    pass already-localized labels (e.g. t('OPT_FEMALE'))."""
    rows = [[InlineKeyboardButton(text=label, callback_data=data)] for label, data in options]
    if with_cancel:
        rows.append(cancel_row())
    return InlineKeyboardMarkup(inline_keyboard=rows)
