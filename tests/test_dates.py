from datetime import date

import pytest

from src.dates import find_dates, passed_dates

TODAY = date(2026, 12, 28)


@pytest.mark.parametrize("text", [
    "jusqu'au 15/01/2026.", "le 15 janvier 2026 [a.pdf, p.1]", "January 15th, 2026",
    "January, 15th 2026", "15 January 2026", "هو 15 يناير 2026", "١٥ يناير ٢٠٢٦", "2026-01-15",
])
def test_date_formats(text):
    assert find_dates(text) == [date(2026, 1, 15)]


def test_first_of_month_and_accents():
    assert find_dates("1er octobre 2025, 10 décembre 2025") == [date(2025, 10, 1), date(2025, 12, 10)]


def test_only_passed_dates_are_returned():
    text = "From September 4, 2026 to September 18, 2026, then April 2, 2027"
    assert passed_dates(text, TODAY) == [date(2026, 9, 4), date(2026, 9, 18)]


def test_today_has_not_passed():
    assert passed_dates("28/12/2026", TODAY) == []


def test_birth_date_rule_is_not_a_passed_deadline():
    assert passed_dates("born on or after April 2, 1992 or April 2, 2002", TODAY) == []


def test_file_names_and_impossible_dates_are_ignored():
    assert find_dates("[calendrier_2026-2027.pdf, p.1] 31/02/2026") == []
