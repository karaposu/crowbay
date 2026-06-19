# filepath: src/tests/test_settlement_backend.py

import pytest

from config import settings
from services import settlement_backend


def test_off_returns_no_backend(monkeypatch):
    monkeypatch.setattr(settings, "SETTLEMENT_BACKEND", "off")
    assert settlement_backend.get_backend() is None


def test_points_backend_selected_and_send_is_noop(monkeypatch):
    monkeypatch.setattr(settings, "SETTLEMENT_BACKEND", "points")
    backend = settlement_backend.get_backend()
    assert isinstance(backend, settlement_backend.PointsBackend)
    assert backend.name == "points"
    # The send is an internal no-op for the throwaway test currency.
    assert backend.send(object()) is None


def test_real_crypto_selected_but_send_unimplemented(monkeypatch):
    monkeypatch.setattr(settings, "SETTLEMENT_BACKEND", "real_crypto")
    backend = settlement_backend.get_backend()
    assert isinstance(backend, settlement_backend.RealCryptoBackend)
    assert backend.name == "real_crypto"
    # The on-chain send lands with the TON rail (step 9), not step 1.
    with pytest.raises(NotImplementedError):
        backend.send(object())
