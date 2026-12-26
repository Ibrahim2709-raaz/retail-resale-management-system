from email_validator import EmailNotValidError, validate_email
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.passwords import hash_password
from app.models.user import User, UserRole

MAX_NAME_LENGTH = 150


class UserError(ValueError):
    """A user could not be saved. The message is safe to show to people."""


def administrator_exists(db: Session) -> bool:
    query = select(User.id).where(User.role == UserRole.ADMINISTRATOR).limit(1)
    return db.scalar(query) is not None


def create_first_administrator(
    db: Session, full_name: str, email: str, password: str
) -> User:
    if administrator_exists(db):
        raise UserError("An administrator already exists.")

    full_name = full_name.strip()
    if not 1 <= len(full_name) <= MAX_NAME_LENGTH:
        raise UserError(f"The name must have 1 to {MAX_NAME_LENGTH} characters.")

    try:
        email = validate_email(email.strip(), check_deliverability=False).normalized.lower()
    except EmailNotValidError as error:
        raise UserError("That email address is not valid.") from error

    if db.scalar(select(User.id).where(User.email == email)) is not None:
        raise UserError("That email is already in use.")

    user = User(
        full_name=full_name,
        email=email,
        password_hash=hash_password(password),
        role=UserRole.ADMINISTRATOR,
    )
    db.add(user)
    db.commit()
    return user
