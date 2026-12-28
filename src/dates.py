"""Find dates in an answer that have already passed (French, English, Arabic).

This is done in code, not by the LLM: small models compare dates badly.
"""
import re
from datetime import date, timedelta

_NAMES = [
    "january janvier يناير جانفي",
    "february février fevrier فبراير فيفري",
    "march mars مارس",
    "april avril أبريل إبريل ابريل أفريل",
    "may mai مايو ماي",
    "june juin يونيو جوان",
    "july juillet يوليو جويلية",
    "august août aout أغسطس اغسطس أوت",
    "september septembre سبتمبر",
    "october octobre أكتوبر اكتوبر",
    "november novembre نوفمبر",
    "december décembre decembre ديسمبر",
]
MONTHS = {name: number for number, names in enumerate(_NAMES, 1) for name in names.split()}
_MONTH = r"\b(" + "|".join(sorted(MONTHS, key=len, reverse=True)) + r")\b"
_DAY = r"(?<!\d)(\d{1,2})(?:er|st|nd|rd|th)?\b"
_YEAR = r"(\d{4})(?!\d)"

DAY_FIRST = re.compile(rf"{_DAY}\s+(?:of\s+)?{_MONTH},?\s+{_YEAR}", re.IGNORECASE)    # 15 janvier 2026
MONTH_FIRST = re.compile(rf"{_MONTH},?\s*{_DAY},?\s+{_YEAR}", re.IGNORECASE)          # January 15th, 2026
NUMERIC = re.compile(rf"(?<!\d)(\d{{1,2}})[/.-](\d{{1,2}})[/.-]{_YEAR}")              # 15/01/2026
ISO = re.compile(r"(?<!\d)(\d{4})-(\d{2})-(\d{2})(?!\d)")                             # 2026-01-15

# Older dates are not deadlines but rules, such as "born on or after April 2, 1992".
MAX_AGE = timedelta(days=3 * 365)


def find_dates(text: str) -> list[date]:
    """Return every full date (day, month, year) in the text, sorted, without duplicates."""
    found = [(y, MONTHS[m.lower()], d) for d, m, y in DAY_FIRST.findall(text)]
    found += [(y, MONTHS[m.lower()], d) for m, d, y in MONTH_FIRST.findall(text)]
    found += [(y, m, d) for d, m, y in NUMERIC.findall(text)]      # day first, as in France
    found += ISO.findall(text)
    dates = set()
    for y, m, d in found:
        try:
            dates.add(date(int(y), int(m), int(d)))
        except ValueError:                  # not a real date, e.g. 31/02/2026
            pass
    return sorted(dates)


def passed_dates(text: str, today: date | None = None) -> list[date]:
    """Return the recent dates in the text that are before today."""
    today = today or date.today()
    return [d for d in find_dates(text) if today - MAX_AGE <= d < today]
