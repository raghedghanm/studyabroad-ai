import pytest

from src.chunking import chunk_text, clean_text


def test_clean_text_removes_hyphenation_and_spaces():
    assert clean_text("inscrip-\ntion   en  ligne") == "inscription en ligne"


def test_empty_text_gives_no_chunks():
    assert chunk_text("   ") == []


def test_short_text_is_one_chunk():
    assert chunk_text("Une seule phrase.") == ["Une seule phrase."]


def test_chunks_respect_size_and_cover_everything():
    text = " ".join(f"Phrase numero {i} sur le visa étudiant." for i in range(200))
    chunks = chunk_text(text, chunk_size=300, overlap=50)
    assert len(chunks) > 1
    assert all(len(c) <= 300 for c in chunks)
    assert "Phrase numero 0 " in chunks[0]
    assert "Phrase numero 199" in chunks[-1]


def test_chunks_overlap():
    text = " ".join(f"Phrase {i}." for i in range(300))
    a, b = chunk_text(text, chunk_size=200, overlap=60)[:2]
    assert a[-30:].split()[-1] in b  # end of chunk 1 appears again in chunk 2


def test_overlap_must_be_smaller_than_size():
    with pytest.raises(ValueError):
        chunk_text("abc", chunk_size=100, overlap=100)
