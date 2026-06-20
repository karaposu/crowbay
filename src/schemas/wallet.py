# filepath: src/schemas/wallet.py

from decimal import Decimal

from pydantic import BaseModel, Field


class FaucetGrant(BaseModel):
    """Operator grants test POINTS to a user (the points-pilot faucet)."""

    user_id: int
    amount: Decimal = Field(gt=0)


class BalanceRead(BaseModel):
    coin: str
    balance: Decimal
