from dataclasses import dataclass


@dataclass
class LoginResult:
    success: bool
    message: str


VALID_USERS = {
    "tester@example.com": "Password123",
    "qa@example.com": "QaTest2026"
}


def validate_login(email: str, password: str) -> LoginResult:
    """Validate a simple login flow.

    Rules:
    - Email and password are required.
    - Email must contain @ and a domain.
    - Password must have at least 8 characters.
    - Credentials must match a registered user.
    """
    if not email or not email.strip():
        return LoginResult(False, "Email is required")

    if not password or not password.strip():
        return LoginResult(False, "Password is required")

    email = email.strip().lower()

    if "@" not in email or "." not in email.split("@")[-1]:
        return LoginResult(False, "Invalid email format")

    if len(password) < 8:
        return LoginResult(False, "Password must have at least 8 characters")

    if VALID_USERS.get(email) != password:
        return LoginResult(False, "Invalid credentials")

    return LoginResult(True, "Login successful")
