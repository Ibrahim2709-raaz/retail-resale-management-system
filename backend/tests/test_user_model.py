from datetime import UTC, datetime, timedelta

import pytest
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.user import User, UserRole


def make_user(**overrides: object) -> User:
    values: dict[str, object] = {
        "full_name": "Test Employee",
        "email": "employee@example.com",
        "password_hash": "not-a-real-hash",
        "role": UserRole.EMPLOYEE,
    }
    return User(**(values | overrides))


def test_new_user_gets_timestamps_and_is_active(db: Session) -> None:
    user = make_user()
    db.add(user)
    db.commit()

    assert abs(datetime.now(UTC) - user.created_at) < timedelta(minutes=1)
    assert user.updated_at == user.created_at
    assert user.is_active is True


def test_editing_a_user_changes_only_updated_at(db: Session) -> None:
    long_ago = datetime(2026, 1, 1, tzinfo=UTC)
    user = make_user(created_at=long_ago, updated_at=long_ago)
    db.add(user)
    db.commit()

    user.full_name = "New Name"
    db.commit()

    assert user.created_at == long_ago
    assert user.updated_at > long_ago


def test_two_users_cannot_share_an_email(db: Session) -> None:
    db.add(make_user())
    db.commit()

    db.add(make_user(full_name="Someone Else"))
    with pytest.raises(IntegrityError):
        db.commit()
