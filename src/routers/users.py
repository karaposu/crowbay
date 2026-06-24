# filepath: src/routers/users.py

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from db.deps import get_db
from db.models import User
from i18n import LANGUAGES
from routers.deps import get_current_user
from schemas.user import (
    LanguagePref,
    NotificationPrefs,
    NotificationRead,
    UserMe,
    VerificationSummary,
)
from services import attributes, notifications

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me/notifications", response_model=list[NotificationRead])
def my_notifications(
    since_id: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """The caller's notification ledger, newest first. Poll with since_id =
    highest id you've seen to fetch only what's new."""
    return notifications.list_for_user(db, user.id, since_id=since_id, limit=limit)


@router.post("/me/notifications", response_model=NotificationPrefs)
def set_notification_prefs(
    body: NotificationPrefs,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> NotificationPrefs:
    user.notifications_muted = body.muted
    return NotificationPrefs(muted=body.muted)


@router.post("/me/language", response_model=LanguagePref)
def set_language(
    body: LanguagePref,
    user: User = Depends(get_current_user),
) -> LanguagePref:
    """Set the caller's UI language. The bot's language picker writes here;
    the value then flows back on /users/me and into server-rendered copy."""
    if body.language not in LANGUAGES:
        raise HTTPException(status_code=422, detail=f"unsupported language: {body.language}")
    user.language = body.language
    return LanguagePref(language=body.language)


@router.get("/me", response_model=UserMe)
def me(user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> UserMe:
    verifications = attributes.list_user_verifications(db, user.id)
    return UserMe(
        id=user.id,
        email=user.email,
        name=user.name,
        telegram_handle=user.telegram_handle,
        is_email_verified=user.is_email_verified,
        phone_number=user.phone_number,
        is_phone_verified=user.phone_verified_at is not None,
        notifications_muted=user.notifications_muted,
        language=user.language,
        created_at=user.created_at,
        verifications=[
            VerificationSummary(
                verification_name=v.verification_type.verification_name,
                status=v.status,
                expires_at=v.expires_at,
            )
            for v in verifications
        ],
        trust_score=None,
    )
