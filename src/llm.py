"""Send the question + retrieved chunks to an LLM."""
import re

import requests

from src import config
from src.lang import language_name

SYSTEM_PROMPT = (
    "You are StudyAbroad AI, an assistant for students who want to study abroad "
    "(France, Japan...). Answer ONLY with information from the CONTEXT below. "
    "If the context does not contain the answer, say clearly that you don't know and "
    "suggest checking the official website. Never invent dates, fees or rules. "
    "The passages in the CONTEXT are numbered. End every sentence or list item with the "
    "number of the passage it comes from, like this: The fee is 50 euros [2]. "
    "Be short and precise.\n"
    "Rules for numbers: copy dates, amounts, scores and ages EXACTLY as they are written "
    "in the context. Never calculate or convert them (for example, never turn a date of "
    "birth into an age). Keep dates and official names in their original form, even when "
    "you answer in another language."
)

# [1]  [1, 3]  [Passage 2]
CITATION = re.compile(r"\[(?:passages?\s*)?(\d+(?:\s*[,،;]\s*\d+)*)\]", re.IGNORECASE)


def build_prompt(question: str, hits: list[dict], lang: str = "en") -> str:
    context = "\n\n".join(f"[{i}] ({h['source']}, p.{h['page']})\n{h['text']}"
                          for i, h in enumerate(hits, 1))
    return (f"CONTEXT:\n{context}\n\nQUESTION: {question}\n\n"
            f"Write your answer in {language_name(lang)}. "
            f"Put the passage number, such as [1], after each fact.")


def expand_citations(text: str, hits: list[dict]) -> str:
    """Turn passage numbers into real sources: [1] -> [file.pdf, p.3].

    Small models copy a number much more reliably than a long file name. Numbers that
    match no passage are removed, because they point to nothing.
    """
    def replace(match: re.Match) -> str:
        numbers = [int(n) for n in re.findall(r"\d+", match.group(1))]
        found = [hits[n - 1] for n in numbers if 1 <= n <= len(hits)]
        labels = [f"[{h['source']}, p.{h['page']}]" for h in found]
        return " ".join(dict.fromkeys(labels))      # no duplicates, same order

    text = CITATION.sub(replace, text)
    # "[1] [2]" can be two chunks of the same page: keep the source once
    return re.sub(r"(\[[^\[\]]+, p\.\d+\])(?:\s*\1)+", r"\1", text)


def generate(question: str, hits: list[dict], lang: str = "en") -> str:
    """Return the LLM's answer, with its citations expanded to [source, p.X]."""
    prompt = build_prompt(question, hits, lang)
    messages = [{"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt}]
    provider = config.LLM_PROVIDER.lower()

    if provider == "ollama":
        r = requests.post(f"{config.OLLAMA_URL}/api/chat", timeout=180, json={
            "model": config.OLLAMA_MODEL, "stream": False, "messages": messages,
            # The last two stop small models from repeating themselves for minutes.
            "options": {"temperature": 0, "repeat_penalty": 1.15, "num_predict": 600},
        })
        r.raise_for_status()
        return expand_citations(r.json()["message"]["content"], hits)

    if provider == "openai":
        r = requests.post(f"{config.OPENAI_BASE_URL}/chat/completions", timeout=180,
                          headers={"Authorization": f"Bearer {config.OPENAI_API_KEY}"},
                          json={"model": config.OPENAI_MODEL, "temperature": 0,
                                "messages": messages})
        r.raise_for_status()
        return expand_citations(r.json()["choices"][0]["message"]["content"], hits)

    return "(LLM disabled: showing retrieved passages only)"
