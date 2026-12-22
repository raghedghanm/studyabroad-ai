"""Step 2: find the chunks most similar to a question."""
from functools import lru_cache

import chromadb
from sentence_transformers import SentenceTransformer

from src import config


@lru_cache(maxsize=1)
def _model() -> SentenceTransformer:
    return SentenceTransformer(config.EMBED_MODEL)


@lru_cache(maxsize=1)
def _collection():
    client = chromadb.PersistentClient(path=str(config.DB_DIR))
    return client.get_collection(config.COLLECTION)


def retrieve(question: str, k: int = config.TOP_K) -> list[dict]:
    """Return the k best chunks with their source, page and similarity score (0-1)."""
    # e5 models expect the prefix "query: " for questions
    q_vec = _model().encode([f"query: {question}"], normalize_embeddings=True)
    res = _collection().query(query_embeddings=q_vec.tolist(), n_results=k)
    hits = []
    for doc, meta, dist in zip(res["documents"][0], res["metadatas"][0], res["distances"][0]):
        hits.append({"text": doc, "source": meta["source"], "page": meta["page"],
                     "score": round(1 - dist, 3)})
    return hits
