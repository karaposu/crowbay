# filepath: src/db/models/payment.py

import enum

from sqlalchemy import Column, DateTime, ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import relationship

from db.base import Base, utcnow


class PaymentType(str, enum.Enum):
    DEPOSIT = "deposit"
    WITHDRAWAL = "withdrawal"
    ESCROW_HOLD = "escrow_hold"
    PAYOUT = "payout"
    COMMISSION = "commission"  # the platform's cut, deducted from the Jumper (−1)
    # The platform's RECEIPT of that cut, credited to the reserved system account (+1).
    # COMMISSION (−1, Jumper) + COMMISSION_CREDIT (+1, system) = a balanced transfer, so
    # the platform's revenue is a real account balance, not a derived aggregate.
    COMMISSION_CREDIT = "commission_credit"
    REFUND = "refund"  # release a held share back to the Launcher (+1, like a deposit)


class PaymentStatus(str, enum.Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"


class Payment(Base):
    """Ledger row. Escrow logic belongs to the payments component; the table
    lands in the backbone so foreign keys and the ledger shape exist."""

    __tablename__ = "payments"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    task_id = Column(Integer, ForeignKey("tasks.id"), nullable=True, index=True)

    payment_type = Column(String(20), nullable=False)
    coin_ticker = Column(String(10), nullable=False, default="USDT")
    # Exact decimal, not float — money math must not carry float rounding (the
    # exactly-once settlement, step 4, relies on this). Numeric is exact on
    # Postgres (production); SQLite dev/test stores it via float (a harmless
    # SAWarning). 9 decimal places covers TON's nanoton.
    amount = Column(Numeric(30, 9), nullable=False)
    status = Column(String(20), nullable=False, default=PaymentStatus.PENDING.value, index=True)
    tx_ref = Column(String(128), nullable=True)

    created_at = Column(DateTime(timezone=True), nullable=False, default=utcnow)

    user = relationship("User", back_populates="payments")
    task = relationship("Task")

    def __repr__(self) -> str:
        return f"<Payment id={self.id} {self.payment_type} {self.amount} {self.status}>"
