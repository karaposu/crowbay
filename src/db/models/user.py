# filepath: src/db/models/user.py

from enum import Enum

from sqlalchemy import Boolean, Column, DateTime, Integer, String
from sqlalchemy.orm import relationship

from db.base import Base, utcnow


class Role(str, Enum):
    """A staff role on the User — the money-sensitivity "diamond" (the deferred
    role-authority backend). A SINGLE role per user; ``None`` (no role) = a
    non-staff user (a member — Telegram users are never staff). ``is_system`` is
    ORTHOGONAL (a reserved-platform-account flag, not a staff role).

    Capabilities derive from the role via ``services.capabilities.ROLE_CAPABILITIES``;
    ``admin``'s set is the union of all (so admin functionally covers everyone)."""

    ADMIN = "admin"          # PLATFORM — money supply / solvency / staff
    OPERATOR = "operator"    # MONEY — release / dispute / edit-task
    MODERATOR = "moderator"  # WORK — verify proofs / extract attributes / admit


class User(Base):
    """One account can act as both Launcher and Jumper; role is per-action.

    Demographic facts deliberately do NOT live here — they live in
    verification_data as verified attributes.
    """

    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    # Both nullable: accounts created through the Telegram bridge have a
    # telegram_id but no email/password. Code must ensure every account has
    # at least one sign-in method (email+password or telegram_id).
    email = Column(String(255), unique=True, nullable=True, index=True)
    password_hash = Column(String(128), nullable=True)
    name = Column(String(100), nullable=True)
    telegram_handle = Column(String(64), nullable=True)
    telegram_id = Column(String(64), nullable=True, index=True)
    is_email_verified = Column(Boolean, nullable=False, default=False)
    # Written only on successful OTP verify — a set phone is a verified phone.
    phone_number = Column(String(20), unique=True, nullable=True, index=True)
    phone_verified_at = Column(DateTime(timezone=True), nullable=True)
    notifications_muted = Column(Boolean, nullable=False, default=False)
    # The member's chosen UI language ("en" | "tr" | "ru"). NULL = not chosen
    # yet (the bot seeds a default from Telegram's language_code and shows the
    # picker). The shared home for language so BOTH the bot and the server
    # (notifications/errors) render in the user's language. Mirrors the
    # per-user-preference shape of notifications_muted.
    language = Column(String(8), nullable=True)
    # Reserved PLATFORM account: the "system" user that holds the commission reserve
    # and is the counterparty for platform-absorbed dispute losses. Exactly one row;
    # not a marketplace participant (no launcher/jumper actions) and excluded from the
    # users list + the per-user money-position aggregates (its balance IS the reserve).
    is_system = Column(Boolean, nullable=False, default=False)
    # Staff role (the deferred role-authority backend, EXPAND phase). NULL = non-staff
    # (a member). One role per user; capabilities derive from it via
    # services.capabilities.ROLE_CAPABILITIES. Stored as the Role enum's string value;
    # orthogonal to is_system. The money-path gates still read OPERATOR_USER_IDS
    # directly until Phase 2 (MIGRATE) cuts them over to require_capability.
    role = Column(String(20), nullable=True)
    # When the user consented to KYC / identity-data processing (Proof Uploading
    # R2). NULL = no consent yet; required before any proof upload.
    kyc_consent_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=utcnow)

    tasks = relationship("Task", back_populates="owner")
    jumps = relationship("Jump", back_populates="jumper")
    payments = relationship("Payment", back_populates="user")
    proofs = relationship("UserProof", back_populates="user")
    verifications = relationship("UserVerification", back_populates="user")
    verification_data = relationship("VerificationData", back_populates="user")

    def __repr__(self) -> str:
        return f"<User id={self.id} email={self.email}>"
