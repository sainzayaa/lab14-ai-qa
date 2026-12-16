"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
from check_staff import (check_accuracy, check_completeness, check_consistency,
                         check_timeliness, check_uniqueness, check_validity, k_anonymity)


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []


UNITS = {"U01": "Компьютерийн ухааны тэнхим", "U02": "Программ хангамжийн тэнхим"}


def lines(found):
    return [n for n, _ in found]


# ---------------- Uniqueness (U2)
def test_u2_same_id_other_person_is_found():
    rows = rows_of(row(), row(lastname="Сүх", firstname="Дорж", email="dorj.s@example.edu"))
    assert lines(check_uniqueness(rows)) == [3]


def test_u2_different_ids_not_counted():
    rows = rows_of(row(), row(staff_id="S10002", lastname="Сүх", firstname="Дорж"))
    assert check_uniqueness(rows) == []


# ---------------- Completeness
def test_c1_empty_required_email_is_found():
    assert lines(check_completeness(rows_of(row(email="")))) == [2]


def test_c2_placeholder_optional_values_are_found():
    rows = rows_of(row(ext_phone="0"), row(room="-"), row(room="мэдээлэл байхгvй"), row(room=" "))
    assert lines(check_completeness(rows)) == [2, 3, 4, 5]


def test_c_empty_optional_and_clean_row_not_counted():
    assert check_completeness(rows_of(row(), row(ext_phone="", room=""))) == []


# ---------------- Validity
def test_v_bad_formats_are_found():
    rows = rows_of(row(email="a@b.edu; c@b.edu"), row(email="a@example"),
                   row(hire_date="2019/03/15"), row(hire_date="2026-13-01"),
                   row(ext_phone="123"), row(room="321a"))   # room-д латин 'a'
    assert lines(check_validity(rows)) == [2, 3, 4, 5, 6, 7]


def test_v7_hire_date_after_as_of_is_found_but_as_of_itself_is_ok():
    rows = rows_of(row(hire_date="2026-09-02"), row(hire_date="2026-09-01"))
    assert lines(check_validity(rows)) == [2]


def test_v_clean_row_and_placeholders_not_counted():
    # орлуулагч утгыг Completeness тоолно, Validity давхар тоолохгүй
    rows = rows_of(row(), row(room="321а"), row(ext_phone="0", room="-"))
    assert check_validity(rows) == []


# ---------------- Consistency
def test_k_latin_letters_spaces_and_categories_are_found():
    rows = rows_of(row(firstname="Tэмүүлэн"), row(lastname=" Сүх"),
                   row(education="MSc"), row(education="Магистр "), row(job_title="Захирал"))
    assert lines(check_consistency(rows)) == [2, 3, 4, 5, 6]


def test_k_clean_and_hyphenated_name_not_counted():
    rows = rows_of(row(), row(lastname="Бат-Эрдэнэ"))
    assert check_consistency(rows) == []


# ---------------- Accuracy
def test_a_unknown_unit_and_wrong_name_are_found():
    rows = rows_of(row(unit_id="U99"), row(unit_name="Программ хангамжийн тэнхим"))
    assert lines(check_accuracy(rows, UNITS)) == [2, 3]


def test_a_matching_unit_not_counted():
    assert check_accuracy(rows_of(row()), UNITS) == []


# ---------------- Timeliness
def test_t1_day_before_boundary_is_stale():
    assert lines(check_timeliness(rows_of(row(updated_at="2024-08-31")))) == [2]


def test_t1_boundary_date_is_not_stale():
    assert check_timeliness(rows_of(row(updated_at="2024-09-01"))) == []


# ---------------- k-anonymity
def test_k_anonymity_unique_combination():
    rows = rows_of(row(), row(staff_id="S10002"), row(staff_id="S10003", education="Доктор"))
    assert k_anonymity(rows) == [4]
