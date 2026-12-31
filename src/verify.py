"""Anti-hallucination check: every number in the answer must appear in the sources.

Example (Experiment 2): the model answered "the age limit is 30" in Arabic, but the
sources only say "born on or after April 2, 1992". "30" is not in the sources -> flagged.
"""
import re

from src.bm25 import ARABIC_DIGITS

CITATION = re.compile(r"\[[^\]]*\]")                        # [file.pdf, p.3]
PAGE_REF = re.compile(r"\b(?:p|page|pages|pp|صفحة)\.?\s*\d+", re.IGNORECASE)
LIST_MARKER = re.compile(r"^\s*\d{1,2}[.)]\s+", re.MULTILINE)   # "1. " at the start of a line
NUMBER = re.compile(r"\d+(?:[.,]\d+)?")


def numbers_in(text: str) -> set[str]:
    text = text.translate(ARABIC_DIGITS)
    text = PAGE_REF.sub(" ", CITATION.sub(" ", text))
    return {n.replace(",", ".") for n in NUMBER.findall(text)}


def unsupported_numbers(answer: str, hits: list[dict]) -> list[str]:
    """Numbers written in the answer that appear in none of the retrieved passages."""
    if not answer:
        return []
    source_numbers = set()
    for h in hits:
        source_numbers |= numbers_in(h["text"])
    answer = LIST_MARKER.sub("", answer)
    return sorted(numbers_in(answer) - source_numbers, key=lambda n: float(n))
