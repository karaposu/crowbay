# filepath: src/bot/flows/verify.py

"""Identity-verification flow (Proof Uploading R2, bot half).

Consent → ID photo → selfie video. The bot forwards only a file REFERENCE (the
gateway's local path); the backend reads the bytes from the shared volume, stores
them encrypted, and writes a UserProof (the bot never handles bytes — the pure
API-client invariant). Until the gateway is configured, accepted files get a
"received" acknowledgement so the UX is exercisable without it.
"""

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import CallbackQuery, Message

from bot import keyboards, texts
from bot.api_client import ApiClient
from config import settings

router = Router(name="verify")

VERIFY_AGREE = "verify:agree"

_ID_PROOF = "government_id_photo"
_SELFIE_PROOF = "selfie_video"


class VerifyFlow(StatesGroup):
    waiting_id = State()
    waiting_selfie = State()


@router.message(Command("verify"))
async def cmd_verify(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(
        texts.VERIFY_CONSENT,
        reply_markup=keyboards.options_kb([("✅ I agree", VERIFY_AGREE)]),
    )


@router.callback_query(F.data == VERIFY_AGREE)
async def cb_agree(query: CallbackQuery, state: FSMContext, api: ApiClient) -> None:
    await query.answer()
    await api.accept_consent(query.from_user.id)
    await state.set_state(VerifyFlow.waiting_id)
    await query.message.answer(texts.VERIFY_ASK_ID, reply_markup=keyboards.cancel_kb())


@router.message(VerifyFlow.waiting_id, F.photo | F.document)
async def on_id(message: Message, state: FSMContext, api: ApiClient) -> None:
    await _ingest(message, api, proof_type=_ID_PROOF)
    await state.set_state(VerifyFlow.waiting_selfie)
    await message.answer(texts.VERIFY_ASK_SELFIE, reply_markup=keyboards.cancel_kb())


@router.message(VerifyFlow.waiting_selfie, F.video | F.document)
async def on_selfie(message: Message, state: FSMContext, api: ApiClient) -> None:
    await _ingest(message, api, proof_type=_SELFIE_PROOF)
    await state.clear()
    await message.answer(texts.VERIFY_DONE)


@router.message(VerifyFlow.waiting_id)
async def on_id_not_a_photo(message: Message) -> None:
    await message.answer(texts.VERIFY_NOT_A_PHOTO, reply_markup=keyboards.cancel_kb())


@router.message(VerifyFlow.waiting_selfie)
async def on_selfie_not_a_video(message: Message) -> None:
    await message.answer(texts.VERIFY_NOT_A_VIDEO, reply_markup=keyboards.cancel_kb())


def _file_of(message: Message):
    """The uploaded file from a photo / video / document message."""
    if message.photo:
        return message.photo[-1]  # the largest PhotoSize
    return message.video or message.document


async def _ingest(message: Message, api: ApiClient, *, proof_type: str) -> None:
    """Forward the file REFERENCE to the backend, or no-op (stub) when the gateway
    isn't configured — server-side size/type limits and storage are enforced there."""
    if not (settings.PROOF_UPLOAD_ENABLED and settings.TELEGRAM_API_BASE):
        return  # stub: accept without storing (no gateway in this build)
    file = _file_of(message)
    tg_file = await message.bot.get_file(file.file_id)
    await api.submit_verification_proof(
        message.from_user.id,
        proof_type=proof_type,
        file_path=tg_file.file_path,
        mime_type=getattr(file, "mime_type", None),
        file_size=getattr(file, "file_size", None),
    )
