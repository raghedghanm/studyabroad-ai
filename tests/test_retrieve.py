"""Search modes, with a fake database and a fake embedding model."""
import time
from concurrent.futures import ThreadPoolExecutor

import chromadb
import numpy as np
import pytest

from src import retrieve as r

# id: (text, embedding). The fake question vector is [1, 0], so "a" is the closest in meaning.
CHUNKS = {"a": ("The interview is online", [0.8, 0.6]),
          "b": ("Bring your passport", [0.6, 0.8]),
          "c": ("The IELTS minimum is 3.5", [0.0, 1.0])}


class FakeCollection:
    def query(self, query_embeddings, n_results):
        return {"ids": [["a", "b"][:n_results]]}        # semantic search misses "c"

    def get(self, ids=None, include=()):
        ids = ids or list(CHUNKS)
        return {"ids": ids, "documents": [CHUNKS[i][0] for i in ids],
                "metadatas": [{"source": f"{i}.pdf", "page": 1} for i in ids],
                "embeddings": [CHUNKS[i][1] for i in ids]}


class FakeModel:
    def encode(self, texts, **kwargs):
        return np.array([[1.0, 0.0]])


@pytest.fixture(autouse=True)
def opened(monkeypatch):
    """Replace the database and the model. Returns the list of database openings."""
    openings = []

    class FakeClient:
        def __init__(self, path):
            openings.append(path)
            time.sleep(0.05)            # leave time for the other threads to arrive

        def get_collection(self, name):
            return FakeCollection()

    monkeypatch.setattr(chromadb, "PersistentClient", FakeClient)
    monkeypatch.setattr(r, "_model", lambda: FakeModel())
    r._collection.cache_clear()
    r._corpus.cache_clear()
    yield openings
    r._collection.cache_clear()
    r._corpus.cache_clear()


def test_simultaneous_first_questions_open_database_once(opened):
    with ThreadPoolExecutor(4) as pool:
        results = list(pool.map(r.retrieve, ["question"] * 4))
    assert len(opened) == 1
    assert all(hits[0]["score"] == 0.8 for hits in results)


def test_semantic_mode_uses_meaning_only():
    hits = r.retrieve("IELTS minimum", mode="semantic")
    assert [h["source"] for h in hits] == ["a.pdf", "b.pdf"]
    assert {h["found_by"] for h in hits} == {"semantic"}


def test_keyword_mode_finds_exact_terms():
    hits = r.retrieve("IELTS minimum", mode="keyword")
    assert [(h["source"], h["found_by"]) for h in hits] == [("c.pdf", "keyword")]


def test_hybrid_mode_adds_what_semantic_search_missed():
    assert "c.pdf" in [h["source"] for h in r.retrieve("IELTS minimum", mode="hybrid")]


def test_hybrid_mode_prefers_chunks_found_by_both():
    first = r.retrieve("passport", mode="hybrid")[0]
    assert first["source"] == "b.pdf" and first["found_by"] == "both"


def test_hybrid_mode_ignores_keywords_for_arabic_questions():
    hits = r.retrieve("ما هو الحد الأدنى لدرجة IELTS؟", mode="hybrid")
    assert {h["found_by"] for h in hits} == {"semantic"}


def test_unknown_mode_is_rejected():
    with pytest.raises(ValueError):
        r.retrieve("question", mode="magic")
