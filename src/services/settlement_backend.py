# filepath: src/services/settlement_backend.py

"""Settlement backends (launchable-MVP step 1).

Decision: the backend switches ONLY the outward send. The ledger, escrow-hold,
release, and the exactly-once gate are shared (services/ledger.py + the later
steps); `points` and `real_crypto` differ only here — the
settlement-payout-refund finding's "only the refund-send differs".

- PointsBackend: the throwaway test currency — settlement is internal, so the
  send is a no-op (the ledger PAYOUT row IS the settlement).
- RealCryptoBackend: the on-chain payout/refund send. Unimplemented until the
  TON rail (step 9); the seam exists now so funding (step 2) and settlement
  (step 4) build against a stable interface from the start.

Mirrors the clarifier's selector (services/clarifier_backend.get_backend).
"""

from config import settings


class SettlementBackendError(Exception):
    """Typed settlement-send failure (parallels ClarifierBackendError)."""


class PointsBackend:
    name = "points"

    def send(self, payment) -> None:
        """No outward send — points settle internally through the ledger."""
        return None


class RealCryptoBackend:
    name = "real_crypto"

    def send(self, payment) -> None:
        """The on-chain payout/refund send — lands with the TON rail (step 9)."""
        raise NotImplementedError(
            "real_crypto send lands with the TON rail (launchable-MVP step 9)"
        )


def get_backend():
    """Settings -> a settlement backend instance, or None when settlement is off."""
    if settings.SETTLEMENT_BACKEND == "points":
        return PointsBackend()
    if settings.SETTLEMENT_BACKEND == "real_crypto":
        return RealCryptoBackend()
    return None  # "off"
