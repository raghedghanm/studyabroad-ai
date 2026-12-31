"""Web API + chat page.

Run:  uvicorn src.api:app --reload
Then open http://127.0.0.1:8000  (chat)  or  http://127.0.0.1:8000/docs  (API docs)
"""
from datetime import date
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from src import config, rag

STATIC_DIR = Path(__file__).resolve().parent.parent / "static"

app = FastAPI(title="StudyAbroad AI", version="0.3.0",
              description="Multilingual RAG assistant for study-abroad questions.")


class AskRequest(BaseModel):
    question: str = Field(..., min_length=3, max_length=500,
                          examples=["What is the age limit for the MEXT scholarship?"])
    k: int = Field(config.TOP_K, ge=1, le=10)
    use_llm: bool = True
    mode: Literal["hybrid", "semantic", "keyword"] = "hybrid"
    lang: Literal["fr", "en", "ar"] | None = Field(
        None, description="Answer language. Leave empty to use the question's language.")


class Source(BaseModel):
    source: str
    page: int
    score: float
    text: str
    found_by: str | None = None


class AskResponse(BaseModel):
    question: str
    language: str
    mode: str = "hybrid"
    answer: str | None
    passed_dates: list[date]    # dates in the answer that are before today
    sources: list[Source]
    warnings: list[str] = []
    unsupported_numbers: list[str] = []     # numbers in the answer that are not in the sources
    timing_ms: dict[str, int]


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "llm_provider": config.LLM_PROVIDER}


@app.post("/ask", response_model=AskResponse)
def ask(req: AskRequest) -> dict:
    try:
        return rag.answer(req.question, req.k, req.use_llm, req.mode, req.lang)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:  # LLM not running, database missing, etc.
        raise HTTPException(status_code=503, detail=f"Service unavailable: {e}")


@app.get("/", include_in_schema=False)
def home() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")
