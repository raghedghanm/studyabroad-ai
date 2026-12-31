"""Anti-hallucination number check."""
from src.verify import numbers_in, unsupported_numbers

HITS = [{"text": "Applicants must have been born on or after April 2, 1992. IELTS 3.5 minimum."}]


def test_invented_age_is_flagged():
    assert unsupported_numbers("The age limit is 30 years.", HITS) == ["30"]


def test_copied_date_is_accepted():
    assert unsupported_numbers("Born on or after April 2, 1992 [mext.pdf, p.1]", HITS) == []


def test_citations_and_page_numbers_are_ignored():
    assert numbers_in("See [guide.pdf, p.7] and page 12.") == set()


def test_arabic_digits_are_understood():
    assert unsupported_numbers("مواليد ٢ أبريل ١٩٩٢", HITS) == []


def test_decimal_scores():
    assert unsupported_numbers("IELTS 3,5", HITS) == []


def test_list_numbering_is_not_flagged():
    assert unsupported_numbers("1. Passport\n2) Photo", [{"text": "Passport and photo"}]) == []
    assert unsupported_numbers("1. The fee is 99 euros", [{"text": "The fee is 50 euros"}]) == ["99"]
