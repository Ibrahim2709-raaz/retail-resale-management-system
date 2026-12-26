import pytest

from app.core.passwords import PasswordRuleError, hash_password, verify_password


def test_hash_uses_argon2id_and_hides_the_password() -> None:
    hashed = hash_password("correct horse battery")

    assert hashed.startswith("$argon2id$")
    assert "correct horse battery" not in hashed


def test_same_password_hashes_differently_each_time() -> None:
    assert hash_password("correct horse battery") != hash_password("correct horse battery")


def test_verify_accepts_only_the_right_password() -> None:
    hashed = hash_password("correct horse battery")

    assert verify_password("correct horse battery", hashed) is True
    assert verify_password("Correct horse battery", hashed) is False
    assert verify_password("", hashed) is False


def test_verify_rejects_a_damaged_hash() -> None:
    assert verify_password("correct horse battery", "not-a-real-hash") is False


def test_password_length_limits() -> None:
    hash_password("a" * 10)
    hash_password("a" * 128)
    with pytest.raises(PasswordRuleError, match="at least 10"):
        hash_password("a" * 9)
    with pytest.raises(PasswordRuleError, match="at most 128"):
        hash_password("a" * 129)


def test_spaces_and_urdu_are_kept_as_typed() -> None:
    password = " میرا پاس ورڈ ہے "
    hashed = hash_password(password)

    assert verify_password(password, hashed) is True
    assert verify_password(password.strip(), hashed) is False
