"""Central settings. Values can be overridden in a .env file (see .env.example)."""
import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

# Folders
RAW_DIR = ROOT / "data" / "raw"          # put your PDFs / .txt / .md files here
VERIFIED_DIR = ROOT / "data" / "verified"  # hand-checked text for pages that extract badly
DB_DIR = ROOT / "data" / "chroma"        # vector database (created automatically)
COLLECTION = os.getenv("COLLECTION", "study_abroad")

# Chunking
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "800"))        # characters per chunk
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "150"))  # characters shared between chunks

# Embeddings: a small multilingual model (French, English, Arabic...)
EMBED_MODEL = os.getenv("EMBED_MODEL", "intfloat/multilingual-e5-small")

# Retrieval
TOP_K = int(os.getenv("TOP_K", "4"))

# LLM: "ollama" (free, runs on your PC), "openai" (any OpenAI-compatible API), or "none"
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "ollama")
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
