# filepath: src/services/system_account.py

"""The reserved PLATFORM account (G3 — the system wallet as a real entity).

A single reserved User (is_system=True) represents the platform itself in the
ledger. It HOLDS the commission reserve — each settled commission credits it via
COMMISSION_CREDIT — and is the counterparty for platform-absorbed dispute losses
(deferred, R6). Its per-coin balance IS the platform's reserve: a real account
position, not a derived Σ COMMISSION aggregate. "Multiple wallets" = this one
account's per-coin balances (POINTS / TON / USDT), not multiple entities.
"""

from decimal import Decimal

from sqlalchemy.orm import Session

from db.models import User
from services import ledger

SYSTEM_EMAIL = "system@crowdjump.internal"  # stable unique identity backstops get-or-create


def system_user(db: Session) -> User:
    """The singleton reserved platform account. Get-or-create — seeded by migration
    in prod; auto-created on first use in tests (which build the schema directly, no
    migrations). The unique email constraint backstops concurrent creation."""
    user = db.query(User).filter(User.is_system.is_(True)).first()
    if user is None:
        user = User(email=SYSTEM_EMAIL, is_system=True)
        db.add(user)
        db.flush()
    return user


def reserve(db: Session, coin: str) -> Decimal:
    """The platform's reserve for one coin = the system account's real ledger balance
    (the accumulated commission it has received)."""
    return ledger.balance(db, system_user(db).id, coin)
