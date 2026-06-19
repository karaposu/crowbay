# filepath: src/db/deps.py

from collections.abc import Generator

from sqlalchemy.orm import Session

from db.engine import SessionLocal


def get_db() -> Generator[Session, None, None]:
    """Request-scoped session: commit on success, rollback on error, always close.

    This is the SINGLE transaction boundary for the HTTP path — the request owns
    the commit; SERVICES NEVER COMMIT (a rolled-back error path must not leave
    partial state behind). A rejection that must persist a side effect (e.g. the
    phone-OTP attempt counter) RETURNS a result so the router emits a 400 without
    raising, committing on this normal path — it does not commit inside a service.
    Non-request callers (the dev seed scripts) own their own transaction.
    """
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()
