"""Step 1: read documents in data/raw, chunk them, embed them, store them in ChromaDB.

Run:  python -m src.ingest            (add --reset to rebuild the database)
"""
import argparse
import hashlib
from pathlib import Path

import chromadb
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer

from src import config
from src.chunking import chunk_text


def load_documents(folder: Path) -> list[dict]:
    """Return one record per page (PDF) or per file (.txt / .md)."""
    pages = []
    for path in sorted(folder.iterdir()):
        suffix = path.suffix.lower()
        if suffix == ".pdf":
            reader = PdfReader(str(path))
            for i, page in enumerate(reader.pages, start=1):
                text = page.extract_text() or ""
                if text.strip():
                    pages.append({"source": path.name, "page": i, "text": text})
        elif suffix in (".txt", ".md"):
            pages.append({"source": path.name, "page": 1,
                          "text": path.read_text(encoding="utf-8", errors="ignore")})
    return pages


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--reset", action="store_true", help="delete and rebuild the collection")
    args = parser.parse_args()

    pages = load_documents(config.RAW_DIR)
    if not pages:
        print(f"No documents found in {config.RAW_DIR}. Add PDFs or .txt files first.")
        return

    # 1) chunk
    records = []
    for p in pages:
        for j, chunk in enumerate(chunk_text(p["text"], config.CHUNK_SIZE, config.CHUNK_OVERLAP)):
            uid = hashlib.md5(f"{p['source']}|{p['page']}|{j}|{chunk}".encode()).hexdigest()
            records.append({"id": uid, "text": chunk,
                            "meta": {"source": p["source"], "page": p["page"], "chunk": j}})
    print(f"{len(pages)} pages -> {len(records)} chunks")

    # 2) embed (e5 models expect the prefix "passage: " for documents)
    model = SentenceTransformer(config.EMBED_MODEL)
    vectors = model.encode([f"passage: {r['text']}" for r in records],
                           normalize_embeddings=True, show_progress_bar=True, batch_size=32)

    # 3) store
    client = chromadb.PersistentClient(path=str(config.DB_DIR))
    if args.reset:
        try:
            client.delete_collection(config.COLLECTION)
        except Exception:
            pass
    col = client.get_or_create_collection(config.COLLECTION, metadata={"hnsw:space": "cosine"})
    batch = 500
    for i in range(0, len(records), batch):
        part = records[i:i + batch]
        col.upsert(ids=[r["id"] for r in part],
                   documents=[r["text"] for r in part],
                   metadatas=[r["meta"] for r in part],
                   embeddings=vectors[i:i + batch].tolist())
    print(f"Stored. Collection '{config.COLLECTION}' now holds {col.count()} chunks.")


if __name__ == "__main__":
    main()
