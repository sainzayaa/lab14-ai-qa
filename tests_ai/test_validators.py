import pytest
from validators import is_valid_email, password_strength


# ==========================================
# 1. is_valid_email() тестүүд
# ==========================================

@pytest.mark.parametrize(
    "email, expected",
    [
        # Зөв и-мэйл
        ("user@gmail.com", True),
        ("admin@company.co", True),
        ("user.name@mail.com", True),

        # Дүрэм 1: @ тэмдэгт яг нэг байх
        ("usergmail.com", False),
        ("user@@gmail.com", False),
        ("user@gmail@com", False),
        ("@gmail.com", False),

        # Дүрэм 2: @-ийн дараа дор хаяж нэг цэг байх
        ("user@gmailcom", False),
        ("user@mail.co", True),
        ("user@a.b", True),
        ("user@.com", True),

        # Дүрэм 3: @-ийн өмнөх хэсэг хоосон биш байх
        ("@gmail.com", False),
        ("user@gmail.com", True),

        # Дүрэм 4: test.com домэйныг хориглох
        ("user@test.com", False),
        ("admin@test.com", False),
        ("user@test.co", True),
        ("user@mail.com", True),
    ]
)
def test_is_valid_email(email, expected):
    assert is_valid_email(email) == expected


# ==========================================
# 2. password_strength() тестүүд
# ==========================================

@pytest.mark.parametrize(
    "password, expected",
    [
        # Weak: урт < 8
        ("", "weak"),
        ("a", "weak"),
        ("abc123", "weak"),
        ("1234567", "weak"),
        ("abcdefg", "weak"),

        # Medium: урт >= 8, зөвхөн тоо эсвэл зөвхөн үсэг
        ("abcdefgh", "medium"),
        ("ABCDEFGH", "medium"),
        ("12345678", "medium"),
        ("87654321", "medium"),

        # Strong: урт >= 8, тоо болон үсэг хоёулаа байна
        ("abc12345", "strong"),
        ("password1", "strong"),
        ("1234567a", "strong"),
        ("Abc12345", "strong"),
        ("abc123!@", "strong"),
    ]
)
def test_password_strength(password, expected):
    assert password_strength(password) == expected


# ==========================================
# 3. password_strength() зааг утгын тест
# ==========================================

@pytest.mark.parametrize(
    "password, expected",
    [
        ("abc1234", "weak"),       # 7 тэмдэгт
        ("abc12345", "strong"),    # 8 тэмдэгт
        ("abcdefgh", "medium"),    # 8 үсэг
        ("12345678", "medium"),    # 8 тоо
        ("abcdefg1", "strong"),    # 8 тэмдэгт, үсэг + тоо
        ("abcdef1", "weak"),       # 7 тэмдэгт, үсэг + тоо
    ]
)
def test_password_strength_boundary(password, expected):
    assert password_strength(password) == expected
