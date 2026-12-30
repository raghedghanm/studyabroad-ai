# StudyAbroad AI 🎓🌍

A multilingual **RAG (Retrieval-Augmented Generation)** assistant that answers questions about
studying abroad (Campus France, MEXT scholarship, visas, documents, deadlines) using **official
documents only**, and **cites its sources**. Works in **French, English and Arabic**.

> Status: 🚧 Week 2 — web API (FastAPI) + chat interface + language detection

## Demo

**AI answer with sources (English)**
![AI answer in English](docs/week2_ai_answer.png)

**Arabic question, right-to-left interface**
![AI answer in Arabic](docs/week2_arabic.png)

**Search only, without the LLM (passages + similarity scores)**
![Passages only](docs/week2_passages.png)

## How it works

```
 PDFs / text ──► clean & chunk ──► multilingual embeddings ──► ChromaDB (vector DB)
                                                                     │
 question ──► embedding ──► top-k similar chunks ◄───────────────────┘
                                   │
                                   ▼
                    LLM (Ollama or API) ──► answer + [source, page]
```

## Tech stack
- **Python 3.11+**
- **pypdf** – text extraction
- **sentence-transformers** – `intfloat/multilingual-e5-small` embeddings (100+ languages)
- **ChromaDB** – local vector database
- **Ollama** (free, local LLM) or any **OpenAI-compatible API**
- **pytest** – tests

## Quick start

```bash
# 1. Create a virtual environment
python -m venv .venv
# Windows: .venv\Scripts\activate     |  Linux/Mac: source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Settings
cp .env.example .env        # Windows: copy .env.example .env

# 4. Put official PDFs in data/raw/  (see WEEK1.md for the list)

# 5. Build the vector database
python -m src.ingest --reset

# 6. Ask questions
python -m src.ask --no-llm "Quelle est la date limite Campus France pour un master ?"
python -m src.ask "What is the age limit for the MEXT research student scholarship?"

# 7. Start the web app
uvicorn src.api:app --reload
# open http://127.0.0.1:8000  (chat)  and  http://127.0.0.1:8000/docs  (API docs)

# 8. Run tests
python -m pytest -q
```

To use a local LLM: install [Ollama](https://ollama.com), then run `ollama pull llama3.2`.

## Project structure
```
studyabroad-ai/
├── data/raw/          # your source documents (not committed)
├── data/verified/     # hand-checked text for PDF pages that extract badly
├── src/
│   ├── config.py      # all settings (.env)
│   ├── chunking.py    # text cleaning + overlapping chunks
│   ├── tables.py      # PDF tables -> sentences (keeps dates next to their titles)
│   ├── ingest.py      # documents -> chunks -> embeddings -> ChromaDB
│   ├── retrieve.py    # question -> top-k chunks
│   ├── lang.py        # language detection (FR / EN / AR)
│   ├── dates.py       # finds dates in an answer that have already passed
│   ├── rag.py         # full pipeline: retrieve + generate + timing
│   ├── llm.py         # prompt + LLM call (Ollama / OpenAI-compatible)
│   ├── evaluate.py    # measures search and answers on eval/questions.jsonl
│   ├── api.py         # FastAPI web API (/ask, /health)
│   └── ask.py         # command-line interface
├── static/index.html  # chat interface
├── notes/             # experiments and observations
└── tests/             # pytest tests
```

## Evaluation
20 questions in English, French and Arabic (`eval/questions.jsonl`), scored by checking for key
words in the passages and answers:

```bash
python -m src.evaluate                  # semantic and hybrid search + AI answers (several minutes)
python -m src.evaluate --no-llm         # search only, fast
python -m src.evaluate --modes hybrid   # one mode only
```

The report is written to `notes/eval_results.md` and replaced at each run.

| Search (`llama3.2` 3B, 4 passages) | Right passage found | Correct answers | Answers with numbers not in the sources |
|---|---|---|---|
| Semantic | 15/18 | 10/19 | 0/20 |
| Hybrid, equal weights | 10/18 | 9/19 | 1/20 |
| **Hybrid, tuned (default)** | **15/18** | **9/19** | **0/20** |

- **Tuning:** with equal weights, keywords pushed good passages out. They now count for 0.3
  against 1.0 for meaning, and are skipped for Arabic questions, because the documents are mostly
  in French and English.
- **Hybrid is not better than semantic:** they are level on search, and one answer of difference
  is not significant with 20 questions.
- **Answers are the weak point:** the tuned version gets 5/7 in English, 3/7 in French and 1/5 in
  Arabic. For 6 questions, the right passage was found but the answer was marked wrong.
- **Limits:** the weights were chosen on these same questions, so the search score may be
  optimistic. Key-word scoring is approximate. Two questions have no answer in the documents
  (hence 18 for search), and one answer must be checked by hand (hence 19).

Detailed reports: [before tuning](notes/eval_before_tuning.md),
[after tuning](notes/eval_hybrid_tuned.md).

## Roadmap
- [x] Week 1 – RAG core in the terminal
- [ ] Week 2 – FastAPI backend + chat interface + language detection
- [ ] Week 3 – Evaluation on 50 questions (accuracy, faithfulness, latency)
- [ ] Week 4 – Docker, CI with GitHub Actions, online deployment

## Disclaimer
Answers come from public official documents and may be outdated. Always check the official
websites (Campus France, Embassy of Japan, etc.).
