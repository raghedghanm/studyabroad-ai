"""The full RAG pipeline in one function, used by the CLI, the web API and the evaluation."""
import time

from src import config
from src.dates import passed_dates
from src.lang import detect_language
from src.verify import unsupported_numbers


def _retrieve(question: str, k: int, mode: str) -> list[dict]:
    from src.retrieve import retrieve       # imported here so tests can replace it
    return retrieve(question, k, mode)


def _generate(question: str, hits: list[dict], lang: str) -> str:
    from src.llm import generate
    return generate(question, hits, lang)


def answer(question: str, k: int = config.TOP_K, use_llm: bool = True,
           mode: str = "hybrid", lang: str | None = None) -> dict:
    """Retrieve passages, optionally generate an answer, check its numbers, time each step.

    `lang` ('fr', 'en' or 'ar') sets the answer language. If None, the question's
    language is detected and used.
    """
    question = question.strip()
    if not question:
        raise ValueError("Question is empty")

    lang = lang or detect_language(question)

    t0 = time.perf_counter()
    hits = _retrieve(question, k, mode)
    t1 = time.perf_counter()
    text = _generate(question, hits, lang) if use_llm else None
    t2 = time.perf_counter()

    bad = unsupported_numbers(text or "", hits)
    warnings = ([f"These numbers are not in the sources, check them: {', '.join(bad)}"]
                if bad else [])

    return {
        "question": question,
        "language": lang,
        "mode": mode,
        "answer": text,
        "passed_dates": passed_dates(text) if text else [],
        "sources": hits,
        "warnings": warnings,
        "unsupported_numbers": bad,
        "timing_ms": {"retrieval": round((t1 - t0) * 1000), "generation": round((t2 - t1) * 1000)},
    }
