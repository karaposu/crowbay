# filepath: src/db/models/settlement.py

"""The settlement record — one row per jump, the exactly-once anchor.

The settlement engine (services.settlement) writes a Settlement per jump *in the same
transaction* as the ledger payout/refund rows. The UNIQUE constraint on `jump_id` is the
database-level exactly-once guarantee: a second settlement of the same jump fails to
insert, which rolls the whole transaction (including the money rows) back. So a jump
settles once — `payout` OR `refund`, never both, never twice. The Payment ledger rows are
the actual money; this row is the decision + the idempotency key.
"""

from sqlalchemy import Column, DateTime, ForeignKey, Integer, String

from db.base import Base, utcnow


class SettlementOutcome:
    PAYOUT = "payout"
    REFUND = "refund"


class Settlement(Base):
    __tablename__ = "settlements"

    id = Column(Integer, primary_key=True)
    # UNIQUE — the exactly-once guarantee (one settlement per jump, ever).
    jump_id = Column(Integer, ForeignKey("jumps.id"), nullable=False, unique=True, index=True)
    task_id = Column(Integer, ForeignKey("tasks.id"), nullable=False, index=True)
    outcome = Column(String(20), nullable=False)  # "payout" | "refund"
    created_at = Column(DateTime(timezone=True), nullable=False, default=utcnow)

    def __repr__(self) -> str:
        return f"<Settlement jump={self.jump_id} {self.outcome}>"
