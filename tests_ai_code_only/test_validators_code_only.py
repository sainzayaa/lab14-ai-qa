import pytest
from validators import is_valid_email, password_strength


# =========================
# is_valid_email tests
# =========================

@pytest.mark.parametrize(
    "email, expected",
    [
        ("user@gmail.com", True),
        ("test@yahoo.com", True),
        ("user@test.com", False),
        ("admin@test.com", False),
        ("invalidemail.com", False),
        ("", False),
        ("@gmail.com", True),
        ("user@", True),
        ("user@test.org", True),
    ]
)
def test_is_valid_email(email, expected):
    assert is_valid_email(email) == expected


# =========================
# password_strength tests
# =========================

@pytest.mark.parametrize(
    "password, expected",
    [
        ("abc12345", "strong"),
        ("password1", "strong"),
        ("abcdefgh", "medium"),
        ("12345678", "medium"),
        ("abc123", "weak"),
        ("1234567", "weak"),
        ("", "weak"),
        ("ABCDEFGH", "medium"),
        ("Abc123!@", "strong"),
        ("1234567a", "strong"),
    ]
)
def test_password_strength(password, expected):
    assert password_strength(password) == expected


# =========================
# Boundary tests
# =========================

@pytest.mark.parametrize(
    "password, expected",
    [
        ("abc1234", "weak"),       # 7 characters
        ("abc12345", "strong"),    # 8 characters
        ("abcdefgh", "medium"),    # Exactly 8 letters
        ("12345678", "medium"),    # Exactly 8 digits
    ]
)
def test_password_strength_boundary(password, expected):
    assert password_strength(password) == expected
