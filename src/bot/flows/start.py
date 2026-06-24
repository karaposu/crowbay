# filepath: src/bot/flows/start.py

"""Entry points: /start, /help, /cancel, /profile and their menu buttons."""

import i18n
from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from bot import keyboards, texts
from bot.api_client import ApiClient
from bot.middleware import cache_language

router = Router(name="start")


@router.message(CommandStart())
async def cmd_start(message: Message, api: ApiClient, state: FSMContext) -> None:
    await state.clear()  # /start always escapes any flow
    user = message.from_user
    await api.ensure_account(user.id, user.username)
    me = await api.me(user.id)
    if not me.get("language"):
        # First contact: no language chosen yet. Show the picker before the
        # welcome (the middleware already seeded the current language from
        # Telegram's language_code, so this prompt renders sensibly).
        await message.answer(texts.CHOOSE_LANGUAGE, reply_markup=keyboards.language_kb())
        return
    await message.answer(texts.WELCOME, reply_markup=keyboards.main_menu())


@router.message(Command("lang"))
async def cmd_lang(message: Message) -> None:
    await message.answer(texts.CHOOSE_LANGUAGE, reply_markup=keyboards.language_kb())


@router.callback_query(F.data == keyboards.MENU_LANGUAGE)
async def cb_language(query: CallbackQuery) -> None:
    await query.answer()
    await query.message.answer(texts.CHOOSE_LANGUAGE, reply_markup=keyboards.language_kb())


@router.callback_query(F.data.startswith(keyboards.LANG_PREFIX))
async def cb_set_language(query: CallbackQuery, api: ApiClient) -> None:
    lang = query.data.removeprefix(keyboards.LANG_PREFIX)
    if lang not in i18n.LANGUAGES:
        await query.answer()
        return
    # The onboarding-vs-change gate: the F2 explainer shows ONLY on the first
    # language pick (the account had no language yet), never on a later /lang
    # change or a returning /start. No schema flag needed — "had no language"
    # is exactly "this is onboarding".
    me = await api.me(query.from_user.id)
    first_pick = not me.get("language")
    await api.set_language(query.from_user.id, lang)
    cache_language(query.from_user.id, lang)
    i18n.set_current_lang(lang)  # render this reply in the just-chosen language
    await query.answer()
    if first_pick:
        # F2 explainer (shown once) → the "Got it" button advances to welcome.
        await query.message.answer(
            texts.EXPLAINER_INTRO + "\n\n" + texts.EXPLAINER_USES,
            reply_markup=keyboards.got_it_kb(),
        )
        return
    # A /lang change: just confirm + the menu.
    await query.message.answer(texts.LANGUAGE_SET)
    await query.message.answer(texts.WELCOME, reply_markup=keyboards.main_menu())


@router.callback_query(F.data == keyboards.GOT_IT)
async def cb_got_it(query: CallbackQuery) -> None:
    await query.answer()
    await query.message.answer(texts.WELCOME, reply_markup=keyboards.main_menu())


@router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    await message.answer(texts.HELP)


@router.callback_query(F.data == keyboards.MENU_HELP)
async def cb_help(query: CallbackQuery) -> None:
    await query.answer()
    await query.message.answer(texts.HELP)


@router.message(Command("cancel"))
async def cmd_cancel(message: Message, state: FSMContext) -> None:
    if await state.get_state() is None:
        await message.answer(texts.NOTHING_TO_CANCEL)
        return
    await state.clear()
    await message.answer(texts.CANCELLED)


@router.callback_query(F.data == keyboards.CANCEL)
async def cb_cancel(query: CallbackQuery, state: FSMContext) -> None:
    await state.clear()
    await query.answer(texts.CB_CANCELLED)
    await query.message.answer(texts.CANCELLED)


def format_profile(me: dict) -> str:
    verifs = me.get("verifications") or []
    vtext = ", ".join(f"{v['verification_name']} ({v['status']})" for v in verifs) or "none yet"
    trust = me.get("trust_score")
    return texts.PROFILE_TEMPLATE.format(
        handle=me.get("telegram_handle") or "—",
        email=me.get("email") or "—",
        verifications=vtext,
        trust=trust if trust is not None else "—",
    )


@router.message(Command("profile"))
async def cmd_profile(message: Message, api: ApiClient) -> None:
    me = await api.me(message.from_user.id)
    await message.answer(format_profile(me))


@router.callback_query(F.data == keyboards.MENU_PROFILE)
async def cb_profile(query: CallbackQuery, api: ApiClient) -> None:
    await query.answer()
    me = await api.me(query.from_user.id)
    await query.message.answer(format_profile(me))
