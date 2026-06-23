# filepath: src/db/seed_admin.py

"""Idempotent bootstrap of the default staff ADMIN account.

The Operator's Seat (the staff dashboard) has no public signup — staff are
invited, not self-served (services.auth has no open-register path for staff). This
seeds the FIRST admin so there is an account to log in with.

Credentials come from the environment (config.settings), NEVER from committed
source — set ADMIN_EMAIL / ADMIN_PASSWORD in .env (gitignored). A password in
committed code would stay in git history forever, even after it's changed.

A seeded role="admin" clears both gates: services.capabilities.is_operator is True
(has a staff role) and capabilities_for returns the full set (admin == the union),
so /auth/me grants the dashboard and every /admin read passes require_operator.

Run from src/:
  python -m db.seed_admin                   # create the admin if missing (idempotent)
  python -m db.seed_admin --reset-password  # also reset an existing admin's password from .env

Safe to re-run. WITHOUT --reset-password an existing admin's password is left
untouched — so a password you change later is never clobbered by a re-seed.
"""

import argparse

from sqlalchemy.orm import Session

from config import settings
from db.engine import SessionLocal
from db.models import Role, User
from services import auth


def seed_admin(session: Session, *, reset_password: bool = False) -> str:
    """Ensure the default admin exists with role=admin. Create-if-missing; never
    overwrites an existing password unless ``reset_password``. Returns a status
    line. No-op (returns a 'skipped' line) when ADMIN_PASSWORD is unset."""
    if not settings.ADMIN_PASSWORD:
        return "skipped — ADMIN_PASSWORD not set in .env"

    email = auth.normalize_email(settings.ADMIN_EMAIL)
    user = auth.get_user_by_email(session, email)

    if user is None:
        session.add(
            User(
                email=email,
                name=settings.ADMIN_NAME,
                password_hash=auth.hash_password(settings.ADMIN_PASSWORD),
                role=Role.ADMIN.value,
                is_email_verified=True,
            )
        )
        session.flush()
        return f"created admin {email} (role=admin)"

    # The account already exists — make sure it carries the admin role, and only
    # touch the password if explicitly asked (so a later change you make sticks).
    changed = []
    if user.role != Role.ADMIN.value:
        user.role = Role.ADMIN.value
        changed.append("role→admin")
    if reset_password:
        user.password_hash = auth.hash_password(settings.ADMIN_PASSWORD)
        changed.append("password reset from .env")
    return f"admin {email} exists — " + (", ".join(changed) if changed else "no change")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--reset-password",
        action="store_true",
        help="reset an existing admin's password from ADMIN_PASSWORD in .env",
    )
    args = parser.parse_args()

    session = SessionLocal()
    try:
        msg = seed_admin(session, reset_password=args.reset_password)
        session.commit()
        print(f"Admin seed: {msg}")
    finally:
        session.close()


if __name__ == "__main__":
    main()
