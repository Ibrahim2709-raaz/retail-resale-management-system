from collections.abc import Iterator

import pytest
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.commands import create_admin
from app.core.passwords import verify_password
from app.models.user import User, UserRole
from app.modules.users.service import UserError, create_first_administrator

PASSWORD = "correct horse battery"


def test_creates_an_active_administrator(db: Session) -> None:
    user = create_first_administrator(db, "  Test Owner ", " Owner@Example.COM ", PASSWORD)

    saved = db.scalars(select(User)).one()
    assert saved.id == user.id
    assert saved.full_name == "Test Owner"
    assert saved.email == "owner@example.com"
    assert saved.role == UserRole.ADMINISTRATOR
    assert saved.is_active is True
    assert verify_password(PASSWORD, saved.password_hash)


def test_refuses_when_an_administrator_exists(db: Session) -> None:
    create_first_administrator(db, "Test Owner", "owner@example.com", PASSWORD)

    with pytest.raises(UserError, match="already exists"):
        create_first_administrator(db, "Intruder", "other@example.com", PASSWORD)


def test_refuses_an_email_already_used_by_an_employee(db: Session) -> None:
    db.add(
        User(
            full_name="Test Employee",
            email="Employee@example.com",
            password_hash="not-a-real-hash",
            role=UserRole.EMPLOYEE,
        )
    )
    db.commit()

    with pytest.raises(UserError, match="email is already in use"):
        create_first_administrator(db, "Test Owner", "employee@example.com", PASSWORD)


@pytest.mark.parametrize(
    ("name", "email", "password", "message"),
    [
        ("   ", "owner@example.com", PASSWORD, "name"),
        ("a" * 151, "owner@example.com", PASSWORD, "name"),
        ("Test Owner", "not-an-email", PASSWORD, "email"),
        ("Test Owner", "owner@example.com", "short", "at least 10"),
    ],
)
def test_bad_details_save_nothing(
    db: Session, name: str, email: str, password: str, message: str
) -> None:
    with pytest.raises(ValueError, match=message):
        create_first_administrator(db, name, email, password)

    assert db.scalars(select(User)).all() == []


@pytest.fixture
def answers(db: Session, monkeypatch: pytest.MonkeyPatch) -> Iterator[list[str]]:
    """Feed answers to the command's prompts and point it at the test session."""
    values: list[str] = []
    monkeypatch.setattr(create_admin, "SessionLocal", lambda: db)
    monkeypatch.setattr("builtins.input", lambda _: values.pop(0))
    monkeypatch.setattr(create_admin, "getpass", lambda _: values.pop(0))
    yield values


def test_command_creates_the_account_without_showing_the_password(
    db: Session, answers: list[str], capsys: pytest.CaptureFixture[str]
) -> None:
    answers += ["Test Owner", "owner@example.com", PASSWORD, PASSWORD]

    assert create_admin.main() == 0

    output = capsys.readouterr()
    assert "owner@example.com" in output.out
    assert PASSWORD not in output.out + output.err
    assert db.scalars(select(User)).one().email == "owner@example.com"


def test_command_stops_when_the_passwords_differ(
    db: Session, answers: list[str], capsys: pytest.CaptureFixture[str]
) -> None:
    answers += ["Test Owner", "owner@example.com", PASSWORD, "something else"]

    assert create_admin.main() == 1
    assert "do not match" in capsys.readouterr().err
    assert db.scalars(select(User)).all() == []


def test_command_refuses_before_asking_anything(
    db: Session, answers: list[str], capsys: pytest.CaptureFixture[str]
) -> None:
    create_first_administrator(db, "Test Owner", "owner@example.com", PASSWORD)

    assert create_admin.main() == 1
    assert "already exists" in capsys.readouterr().err
