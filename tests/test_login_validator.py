import pytest

from qa_basics.login_validator import validate_login


def test_valid_login_returns_success():
    result = validate_login("tester@example.com", "Password123")

    assert result.success is True
    assert result.message == "Login successful"


@pytest.mark.parametrize("email", ["", "   ", None])
def test_login_requires_email(email):
    result = validate_login(email, "Password123")

    assert result.success is False
    assert result.message == "Email is required"


@pytest.mark.parametrize("password", ["", "   ", None])
def test_login_requires_password(password):
    result = validate_login("tester@example.com", password)

    assert result.success is False
    assert result.message == "Password is required"


@pytest.mark.parametrize("email", ["tester", "tester@", "tester@example"])
def test_login_rejects_invalid_email_format(email):
    result = validate_login(email, "Password123")

    assert result.success is False
    assert result.message == "Invalid email format"


def test_login_rejects_short_password():
    result = validate_login("tester@example.com", "123")

    assert result.success is False
    assert result.message == "Password must have at least 8 characters"


def test_login_rejects_invalid_credentials():
    result = validate_login("tester@example.com", "WrongPassword123")

    assert result.success is False
    assert result.message == "Invalid credentials"
