import time
from concurrent.futures import ThreadPoolExecutor

import chromadb
import numpy as np

from src import retrieve as r


def test_simultaneous_first_questions_open_database_once(monkeypatch):
    opened = []

    class FakeCollection:
        def query(self, **kwargs):
            return {"documents": [["text"]], "metadatas": [[{"source": "a.pdf", "page": 1}]],
                    "distances": [[0.2]]}

    class FakeClient:
        def __init__(self, path):
            opened.append(path)
            time.sleep(0.05)            # leave time for the other threads to arrive

        def get_collection(self, name):
            return FakeCollection()

    class FakeModel:
        def encode(self, texts, **kwargs):
            return np.zeros((1, 3))

    monkeypatch.setattr(chromadb, "PersistentClient", FakeClient)
    monkeypatch.setattr(r, "_model", lambda: FakeModel())
    r._collection.cache_clear()
    try:
        with ThreadPoolExecutor(4) as pool:
            results = list(pool.map(r.retrieve, ["question"] * 4))
    finally:
        r._collection.cache_clear()
    assert len(opened) == 1
    assert all(hits[0]["score"] == 0.8 for hits in results)
