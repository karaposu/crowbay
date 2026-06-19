# filepath: src/tests/test_bot_verify.py

"""Identity-verification bot flow (Proof Uploading R2, bot half): consent → ID →
selfie. Real handlers + the real API in-process (ASGITransport); the file steps
stub without a gateway, so the flow is exercisable end to end with no Telegram.
"""

import httpx
import pytest

from app import app
from bot.api_client import ApiClient
from bot.flows import verify


class FakeUser:
    def __init__(self, tg_id, username="kyccrow"):
        self.id = tg_id
        self.username = username


class FakeMessage:
    def __init__(self, text="", user=None):
        self.text = text
        self.from_user = user
        self.photo = None
        self.video = None
        self.document = None
        self.sent = []

    async def answer(self, text, reply_markup=None, **kwargs):
        self.sent.append(text)

    @property
    def last(self):
        return self.sent[-1] if self.sent else ""


class FakeQuery:
    def __init__(self, data, user, message=None):
        self.data = data
        self.from_user = user
        self.message = message or FakeMessage(user=user)
        self.answers = []

    async def answer(self, text="", **kwargs):
        self.answers.append(text)


class FakeState:
    def __init__(self):
        self._state = None
        self._data = {}

    async def set_state(self, state=None):
        self._state = state

    async def get_state(self):
        return self._state

    async def clear(self):
        self._state = None
        self._data = {}


class FakeFile:
    def __init__(self, file_id="f1", size=1000):
        self.file_id = file_id
        self.file_size = size


@pytest.fixture()
async def api():
    client = ApiClient("http://test", "test-bridge-secret", transport=httpx.ASGITransport(app=app))
    yield client
    await client.close()


async def test_verify_flow_consent_then_id_then_selfie(api):
    user = FakeUser(36001)
    state = FakeState()

    # /verify → consent prompt
    msg = FakeMessage("/verify", user)
    await verify.cmd_verify(msg, state)
    assert "agree" in msg.last.lower()

    # agree → consent recorded (real API), asks for the ID
    q = FakeQuery(verify.VERIFY_AGREE, user)
    await verify.cb_agree(q, state, api)
    assert state._state == verify.VerifyFlow.waiting_id
    assert "ID" in q.message.last

    # send the ID photo → stub (no gateway), asks for the selfie
    id_msg = FakeMessage("", user)
    id_msg.photo = [FakeFile("id_photo")]
    await verify.on_id(id_msg, state, api)
    assert state._state == verify.VerifyFlow.waiting_selfie
    assert "selfie" in id_msg.last.lower()

    # send the selfie video → stub, flow done + cleared
    selfie = FakeMessage("", user)
    selfie.video = FakeFile("selfie_vid")
    await verify.on_selfie(selfie, state, api)
    assert state._state is None
    assert "your proofs are in" in selfie.last.lower()


async def test_verify_consent_is_recorded(api, db_session):
    user = FakeUser(36002)
    state = FakeState()
    q = FakeQuery(verify.VERIFY_AGREE, user)
    await verify.cb_agree(q, state, api)

    from db.models import User

    u = db_session.query(User).filter(User.telegram_id == str(user.id)).one()
    assert u.kyc_consent_at is not None


async def test_verify_id_step_rejects_non_photo(api):
    user = FakeUser(36003)
    state = FakeState()
    await state.set_state(verify.VerifyFlow.waiting_id)
    msg = FakeMessage("here is text instead of a photo", user)
    await verify.on_id_not_a_photo(msg)
    assert "photo" in msg.last.lower()
