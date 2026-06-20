# filepath: src/routers/wallet.py

from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from db.deps import get_db
from db.models import User
from routers.deps import get_current_user
from schemas.wallet import BalanceRead, FaucetGrant
from services import audit, ledger, wallet

router = APIRouter(prefix="/wallet", tags=["wallet"])


def _request_id(request: Request) -> str | None:
    return getattr(request.state, "request_id", None)


@router.get("/balance", response_model=BalanceRead)
def get_balance(
    user: User = Depends(get_current_user), db: Session = Depends(get_db)
) -> BalanceRead:
    """The caller's own POINTS balance — the way to see the loop moved money."""
    return BalanceRead(coin=ledger.POINTS, balance=ledger.balance(db, user.id, ledger.POINTS))


@router.post("/faucet", response_model=BalanceRead)
def faucet(
    body: FaucetGrant,
    request: Request,
    operator: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> BalanceRead:
    """Operator-gated: grant test POINTS to a user (the points-pilot faucet)."""
    wallet.grant_points(db, operator, body.user_id, body.amount)
    audit.record(
        db,
        "wallet.faucet_granted",
        actor_id=operator.id,
        target_type="user",
        target_id=body.user_id,
        payload={"amount": str(body.amount)},
        request_id=_request_id(request),
    )
    return BalanceRead(
        coin=ledger.POINTS, balance=ledger.balance(db, body.user_id, ledger.POINTS)
    )
