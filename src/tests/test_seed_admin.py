# filepath: src/tests/test_seed_admin.py

"""The default-admin bootstrap seed (db.seed_admin) — idempotent, env-driven."""

from config import settings
from db.models import User
from db.seed_admin import seed_admin
from services import auth


def test_seed_admin_creates_admin_with_role(db_session, monkeypatch):
    monkeypatch.setattr(settings, "ADMIN_EMAIL", "boot@example.com")
    monkeypatch.setattr(settings, "ADMIN_PASSWORD", "S3cret!pw")
    monkeypatch.setattr(settings, "ADMIN_NAME", "admin")

    seed_admin(db_session)

    u = auth.get_user_by_email(db_session, "boot@example.com")
    assert u is not None
    assert u.role == "admin"  # clears require_operator + grants every capability
    assert u.name == "admin"
    assert u.is_email_verified is True
    assert auth.verify_password("S3cret!pw", u.password_hash)


def test_seed_admin_is_idempotent_and_keeps_password(db_session, monkeypatch):
    monkeypatch.setattr(settings, "ADMIN_EMAIL", "boot2@example.com")
    monkeypatch.setattr(settings, "ADMIN_PASSWORD", "first-pw-aaa")
    seed_admin(db_session)
    id1 = auth.get_user_by_email(db_session, "boot2@example.com").id

    # Re-seed with a DIFFERENT env password: must NOT make a 2nd account and must
    # NOT overwrite the existing password (a later manual change has to stick).
    monkeypatch.setattr(settings, "ADMIN_PASSWORD", "different-pw-bbb")
    seed_admin(db_session)

    u = auth.get_user_by_email(db_session, "boot2@example.com")
    assert u.id == id1
    assert auth.verify_password("first-pw-aaa", u.password_hash)  # unchanged
    assert not auth.verify_password("different-pw-bbb", u.password_hash)
    assert db_session.query(User).filter_by(email="boot2@example.com").count() == 1


def test_seed_admin_reset_password_flag_rotates_from_env(db_session, monkeypatch):
    monkeypatch.setattr(settings, "ADMIN_EMAIL", "boot3@example.com")
    monkeypatch.setattr(settings, "ADMIN_PASSWORD", "old-pw-111")
    seed_admin(db_session)

    monkeypatch.setattr(settings, "ADMIN_PASSWORD", "new-pw-222")
    seed_admin(db_session, reset_password=True)

    u = auth.get_user_by_email(db_session, "boot3@example.com")
    assert auth.verify_password("new-pw-222", u.password_hash)


def test_seed_admin_promotes_existing_member_account(db_session, monkeypatch):
    # A plain member already owns the admin email → gets role=admin, password kept.
    member = auth.register_user(db_session, "boot4@example.com", "member-pw-zzz")
    assert member.role is None
    monkeypatch.setattr(settings, "ADMIN_EMAIL", "boot4@example.com")
    monkeypatch.setattr(settings, "ADMIN_PASSWORD", "ignored-because-exists")

    seed_admin(db_session)

    assert member.role == "admin"
    assert auth.verify_password("member-pw-zzz", member.password_hash)  # untouched


def test_seed_admin_skipped_when_password_unset(db_session, monkeypatch):
    monkeypatch.setattr(settings, "ADMIN_EMAIL", "boot5@example.com")
    monkeypatch.setattr(settings, "ADMIN_PASSWORD", None)

    msg = seed_admin(db_session)

    assert "skipped" in msg
    assert auth.get_user_by_email(db_session, "boot5@example.com") is None


def test_default_admin_email_validates(db_session):
    # The config default (admin@crowdjump.com) must pass email validation, else the
    # seed would 400 for the founder on first run. (.local is reserved → rejected.)
    assert auth.normalize_email("admin@crowdjump.com") == "admin@crowdjump.com"
