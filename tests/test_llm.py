from src.llm import build_prompt, expand_citations

HITS = [{"source": "mext.pdf", "page": 2, "text": "Age rule"},
        {"source": "aizu.pdf", "page": 4, "text": "Dates"}]


def test_prompt_numbers_passages_and_sets_language():
    prompt = build_prompt("Age ?", HITS, "fr")
    assert "[1] (mext.pdf, p.2)" in prompt and "[2] (aizu.pdf, p.4)" in prompt
    assert "French" in prompt


def test_citation_number_becomes_source():
    assert expand_citations("Born after 1992 [1].", HITS) == "Born after 1992 [mext.pdf, p.2]."


def test_several_numbers_in_one_citation():
    assert expand_citations("Yes [1, 2]", HITS) == "Yes [mext.pdf, p.2] [aizu.pdf, p.4]"


def test_unknown_number_is_removed():
    assert "[" not in expand_citations("Yes [9]", HITS)


def test_repeated_source_is_shown_once():
    same_page = [HITS[0], dict(HITS[0], text="More")]
    assert expand_citations("Yes [1] [2]", same_page) == "Yes [mext.pdf, p.2]"
