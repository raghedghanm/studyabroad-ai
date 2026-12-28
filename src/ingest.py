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
from src.tables import extract_tables


def load_verified(path: Path, folder: Path) -> dict[int, list[str]]:
    """Return {page: passages} from hand-checked text, for pages that extract badly.

    Files are named <pdf name>.p<page>.txt. The first line holds the SHA-256 of the PDF that
    was checked, so the text is ignored if the PDF is replaced (new year, new dates).
    """
    pages = {}
    for file in sorted(folder.glob(f"{path.stem}.p*.txt")):
        first, _, body = file.read_text(encoding="utf-8").partition("\n")
        if first.strip() != f"sha256: {hashlib.sha256(path.read_bytes()).hexdigest()}":
            print(f"WARNING: {file.name} ignored: {path.name} has changed since it was checked.")
            continue
        number = int(file.stem.rsplit(".p", 1)[1])
        pages[number] = [p.strip() for p in body.split("\n\n") if p.strip()]
    return pages


def load_documents(folder: Path, verified_dir: Path = config.VERIFIED_DIR) -> list[dict]:
    """Return one record per page (PDF), per table row, or per file (.txt / .md)."""
    pages = []
    for path in sorted(folder.iterdir()):
        suffix = path.suffix.lower()
        if suffix == ".pdf":
            reader = PdfReader(str(path))
            verified = load_verified(path, verified_dir)
            tables = extract_tables(path)
            for i, page in enumerate(reader.pages, start=1):
                if i in verified:           # replaces everything extracted from the page
                    pages += [{"source": path.name, "page": i, "text": t} for t in verified[i]]
                    continue
                pages += [{"source": path.name, "page": i, "text": t} for t in tables.get(i, [])]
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
    counters = {}                           # chunk number within each page
    for p in pages:
        for chunk in chunk_text(p["text"], config.CHUNK_SIZE, config.CHUNK_OVERLAP):
            key = (p["source"], p["page"])
            j = counters[key] = counters.get(key, -1) + 1
            uid = hashlib.md5(f"{p['source']}|{p['page']}|{j}|{chunk}".encode()).hexdigest()
            records.append({"id": uid, "text": chunk,
                            "meta": {"source": p["source"], "page": p["page"], "chunk": j}})
    print(f"{len(pages)} pages and table rows -> {len(records)} chunks")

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
