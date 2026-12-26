from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerificationError

MIN_PASSWORD_LENGTH = 10
MAX_PASSWORD_LENGTH = 128  # Hashing is slow on purpose, so very long input is refused.

_hasher = PasswordHasher()  # Uses Argon2id with a new random salt for every password.


class PasswordRuleError(ValueError):
    """The password does not meet the length rule."""


def hash_password(password: str) -> str:
    if len(password) < MIN_PASSWORD_LENGTH:
        raise PasswordRuleError(
            f"The password must have at least {MIN_PASSWORD_LENGTH} characters."
        )
    if len(password) > MAX_PASSWORD_LENGTH:
        raise PasswordRuleError(
            f"The password can have at most {MAX_PASSWORD_LENGTH} characters."
        )
    return _hasher.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    try:
        return _hasher.verify(password_hash, password)
    except (VerificationError, InvalidHashError):
        return False
