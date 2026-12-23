"""Send the question + retrieved chunks to an LLM."""
import requests

from src import config
from src.lang import language_name

SYSTEM_PROMPT = (
    "You are StudyAbroad AI, an assistant for students who want to study abroad "
    "(France, Japan...). Answer ONLY with information from the CONTEXT below. "
    "If the context does not contain the answer, say clearly that you don't know and "
    "suggest checking the official website. Never invent dates, fees or rules. "
    "Cite sources as [source, p.X]. Be short and precise."
)


def build_prompt(question: str, hits: list[dict], lang: str = "en") -> str:
    context = "\n\n".join(f"[{h['source']}, p.{h['page']}]\n{h['text']}" for h in hits)
    return (f"CONTEXT:\n{context}\n\nQUESTION: {question}\n\n"
            f"Write your answer in {language_name(lang)}.")


def generate(question: str, hits: list[dict], lang: str = "en") -> str:
    prompt = build_prompt(question, hits, lang)
    messages = [{"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt}]
    provider = config.LLM_PROVIDER.lower()

    if provider == "ollama":
        r = requests.post(f"{config.OLLAMA_URL}/api/chat", timeout=180, json={
            "model": config.OLLAMA_MODEL, "stream": False, "messages": messages,
            "options": {"temperature": 0},
        })
        r.raise_for_status()
        return r.json()["message"]["content"]

    if provider == "openai":
        r = requests.post(f"{config.OPENAI_BASE_URL}/chat/completions", timeout=180,
                          headers={"Authorization": f"Bearer {config.OPENAI_API_KEY}"},
                          json={"model": config.OPENAI_MODEL, "temperature": 0,
                                "messages": messages})
        r.raise_for_status()
        return r.json()["choices"][0]["message"]["content"]

    return "(LLM disabled: showing retrieved passages only)"
