"""Оюутны өөрийн бичсэн тест (AI биш): спецификаци тодорхойгүй тохиолдлын шийдвэр."""
import pytest
from validators import is_valid_email


@pytest.mark.parametrize(
    "email, expected",
    [
        ("a@.com", True),        # дүрэм 2-ыг үгчлэн: '@'-ийн дараа '.' байна
        ("A@TEST.COM", False),   # домэйн том/жижиг үсэг ялгахгүй тул test.com
        ("user@", False),        # '@'-ийн дараа '.' байхгүй (дүрэм 2)
        ("", False),             # '@' байхгүй (дүрэм 1)
    ],
)
def test_ambiguous_email_decisions(email, expected):
    assert is_valid_email(email) == expected
