# filepath: src/services/wallet.py

"""Wallet operations — balance read + the POINTS faucet (the points pilot's money-in).

The faucet is the test-currency stand-in for a real deposit: an operator grants
POINTS to an invited user so they can fund tasks. For real crypto, money enters
via an on-chain deposit instead (the TON rail, later); the ledger row is the same
DEPOSIT either way. Operator-gated; never commits (the request boundary commits).
"""

from decimal import Decimal

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from config import settings
from db.models import Payment, User
from services import ledger


def grant_points(
    db: Session, operator: User, target_user_id: int, amount: Decimal
) -> Payment:
    """Operator-gated: credit `amount` POINTS to a user (a COMPLETED DEPOSIT row)."""
    if operator.id not in settings.OPERATOR_USER_IDS:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Operator access required")
    if amount <= 0:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "amount must be positive")
    target = db.get(User, target_user_id)
    if target is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "User not found")
    return ledger.credit(db, target.id, ledger.POINTS, Decimal(amount))
