"""The full RAG pipeline in one function, used by both the CLI and the web API."""
import time

from src import config
from src.dates import passed_dates
from src.lang import detect_language


def _retrieve(question: str, k: int) -> list[dict]:
    from src.retrieve import retrieve       # imported here so tests can replace it
    return retrieve(question, k)


def _generate(question: str, hits: list[dict], lang: str) -> str:
    from src.llm import generate
    return generate(question, hits, lang)


def answer(question: str, k: int = config.TOP_K, use_llm: bool = True,
           lang: str | None = None) -> dict:
    """Retrieve passages, optionally generate an answer, and time each step.

    `lang` ('fr', 'en' or 'ar') sets the answer language. If None, the question's
    language is detected and used.
    """
    question = question.strip()
    if not question:
        raise ValueError("Question is empty")

    lang = lang or detect_language(question)

    t0 = time.perf_counter()
    hits = _retrieve(question, k)
    t1 = time.perf_counter()
    text = _generate(question, hits, lang) if use_llm else None
    t2 = time.perf_counter()

    return {
        "question": question,
        "language": lang,
        "answer": text,
        "passed_dates": passed_dates(text) if text else [],
        "sources": hits,
        "timing_ms": {"retrieval": round((t1 - t0) * 1000), "generation": round((t2 - t1) * 1000)},
    }
