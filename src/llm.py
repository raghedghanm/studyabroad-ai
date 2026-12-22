"""Step 3: send the question + retrieved chunks to an LLM."""
import requests

from src import config

SYSTEM_PROMPT = (
    "You are StudyAbroad AI, an assistant for students who want to study abroad "
    "(France, Japan...). Answer ONLY with information from the CONTEXT below. "
    "If the context does not contain the answer, say you don't know and suggest the "
    "official website. Cite sources as [source, p.X]. Answer in the same language as "
    "the question (French, English or Arabic). Be short and precise."
)


def build_prompt(question: str, hits: list[dict]) -> str:
    context = "\n\n".join(f"[{h['source']}, p.{h['page']}]\n{h['text']}" for h in hits)
    return f"CONTEXT:\n{context}\n\nQUESTION: {question}"


def generate(question: str, hits: list[dict]) -> str:
    prompt = build_prompt(question, hits)
    provider = config.LLM_PROVIDER.lower()

    if provider == "ollama":
        r = requests.post(f"{config.OLLAMA_URL}/api/chat", timeout=120, json={
            "model": config.OLLAMA_MODEL, "stream": False,
            "messages": [{"role": "system", "content": SYSTEM_PROMPT},
                         {"role": "user", "content": prompt}],
        })
        r.raise_for_status()
        return r.json()["message"]["content"]

    if provider == "openai":
        r = requests.post(f"{config.OPENAI_BASE_URL}/chat/completions", timeout=120,
                          headers={"Authorization": f"Bearer {config.OPENAI_API_KEY}"},
                          json={"model": config.OPENAI_MODEL, "temperature": 0,
                                "messages": [{"role": "system", "content": SYSTEM_PROMPT},
                                             {"role": "user", "content": prompt}]})
        r.raise_for_status()
        return r.json()["choices"][0]["message"]["content"]

    return "(LLM disabled: showing retrieved passages only)"
