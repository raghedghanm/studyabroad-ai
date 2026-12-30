"""Step 2: find the chunks that best match a question.

Three modes:
  semantic - embeddings only (Week 1-2 behaviour)
  keyword  - BM25 only
  hybrid   - both, merged with Reciprocal Rank Fusion (default since Week 3)
"""
from functools import lru_cache
from threading import Lock

import chromadb
import numpy as np
from sentence_transformers import SentenceTransformer

from src import config
from src.bm25 import BM25, rrf_fuse
from src.lang import detect_language

MODES = ("hybrid", "semantic", "keyword")
CANDIDATES = 20     # how many results each method proposes before fusion

# Chosen by measuring on eval/questions.jsonl. With equal weights, keywords pushed good
# passages out: 10/18 questions found, against 15/18 with these values.
KEYWORD_WEIGHT = 0.3    # meaning counts 1.0
RRF_C = 10

# The web API answers requests in parallel, but ChromaDB must be opened by one at a time.
_load_lock = Lock()


@lru_cache(maxsize=1)
def _model() -> SentenceTransformer:
    return SentenceTransformer(config.EMBED_MODEL)


@lru_cache(maxsize=1)
def _collection():
    client = chromadb.PersistentClient(path=str(config.DB_DIR))
    return client.get_collection(config.COLLECTION)


@lru_cache(maxsize=1)
def _corpus() -> tuple[list[str], list[str], list[dict], BM25]:
    """Load every chunk once and build the BM25 index (restart the app after re-ingesting)."""
    data = _collection().get(include=["documents", "metadatas"])
    return data["ids"], data["documents"], data["metadatas"], BM25(data["documents"])


def _query_vector(question: str) -> np.ndarray:
    # e5 models expect the prefix "query: " for questions
    return _model().encode([f"query: {question}"], normalize_embeddings=True)[0]


def _semantic_ids(q_vec: np.ndarray, n: int) -> list[str]:
    res = _collection().query(query_embeddings=[q_vec.tolist()], n_results=n)
    return res["ids"][0]


def _keyword_ids(question: str, n: int) -> list[str]:
    ids, _, _, bm25 = _corpus()
    return [ids[i] for i in bm25.top(question, n)]


def retrieve(question: str, k: int = config.TOP_K, mode: str = "hybrid") -> list[dict]:
    """Return the k best chunks with source, page, similarity score (0-1) and how they were found."""
    if mode not in MODES:
        raise ValueError(f"mode must be one of {MODES}")

    with _load_lock:            # load everything once, before the parallel work starts
        _model()
        _collection()
        if mode != "semantic":
            _corpus()

    q_vec = _query_vector(question)
    sem = _semantic_ids(q_vec, CANDIDATES) if mode != "keyword" else []
    # The documents are mostly in French and English: an Arabic question shares only a few
    # words with them ("MEXT", "Campus France"), so keywords would add noise.
    use_keywords = mode == "keyword" or (mode == "hybrid" and detect_language(question) != "ar")
    kw = _keyword_ids(question, CANDIDATES) if use_keywords else []

    if mode == "semantic":
        chosen = sem[:k]
    elif mode == "keyword":
        chosen = kw[:k]
    else:
        chosen = [item for item, _ in rrf_fuse([sem, kw], RRF_C, [1.0, KEYWORD_WEIGHT])][:k]
    if not chosen:
        return []

    # Fetch text + embeddings so every hit gets a real similarity score
    got = _collection().get(ids=chosen, include=["documents", "metadatas", "embeddings"])
    by_id = {i: (d, m, e) for i, d, m, e in
             zip(got["ids"], got["documents"], got["metadatas"], got["embeddings"])}

    hits = []
    for cid in chosen:
        doc, meta, emb = by_id[cid]
        found = ("both" if cid in sem and cid in kw else "semantic" if cid in sem else "keyword")
        hits.append({"text": doc, "source": meta["source"], "page": meta["page"],
                     "score": round(float(np.dot(q_vec, np.asarray(emb))), 3),
                     "found_by": found})
    return hits
