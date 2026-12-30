"""Keyword search and rank fusion."""
from src.bm25 import BM25, normalize, rrf_fuse, tokenize

DOCS = [
    "Application period: April 2 to April 16, 2027. Results: June 11, 2027.",
    "The University of Aizu offers research in computer science and software engineering.",
    "Les traductions doivent être faites par un traducteur assermenté.",
]


def test_normalize_removes_accents_and_converts_arabic_digits():
    assert normalize("Assermenté ١٩٩٢") == "assermente 1992"


def test_tokenize_drops_stopwords():
    assert tokenize("What is the application period?") == ["application", "period"]


def test_bm25_finds_exact_words_and_numbers():
    bm = BM25(DOCS)
    assert bm.top("application period April 2027", 1) == [0]


def test_bm25_ignores_accents_in_query():
    assert BM25(DOCS).top("traducteur assermente", 1) == [2]


def test_bm25_returns_nothing_for_unknown_words():
    assert BM25(DOCS).top("harvard", 3) == []


def test_rrf_prefers_items_found_by_both_methods():
    fused = rrf_fuse([["a", "b", "c"], ["c", "d", "b"]])
    order = [item for item, _ in fused]
    assert order[0] in ("b", "c") and set(order[:2]) == {"b", "c"}


def test_rrf_weights_change_the_winner():
    assert rrf_fuse([["a"], ["b"]], weights=[1.0, 0.3])[0][0] == "a"
    assert rrf_fuse([["a"], ["b"]], weights=[0.3, 1.0])[0][0] == "b"
