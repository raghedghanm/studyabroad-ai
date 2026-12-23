# Week 2 – Turn it into a web app 🌐

**Goal by Sunday:** open your browser, type a question in French, English or Arabic, and get an
AI answer with clickable sources. About 2–3 hours a day.

---

## Day 1 – Install the update + understand the new files
- [ ] Copy the new files into your project (see "How to install this update" below)
- [ ] `pip install -r requirements.txt`
- [ ] `python -m pytest -q` → **15 tests should pass**
- [ ] Read the new files in this order: `lang.py` → `rag.py` → `api.py` → `static/index.html`
- [ ] Learn: what is a REST API? What is JSON? What is FastAPI? (search "FastAPI tutorial first steps")

## Day 2 – Run the API
- [ ] Make sure Ollama is running (or `LLM_PROVIDER=openai` in `.env`)
- [ ] Start the server: `uvicorn src.api:app --reload`
- [ ] Open **http://127.0.0.1:8000/docs** → try `POST /ask` with "Try it out"
- [ ] Try `GET /health`
- [ ] Learn: status codes 200, 400, 422, 503 — when does your API return each one?

## Day 3 – Use the chat page
- [ ] Open **http://127.0.0.1:8000**
- [ ] Ask your 10 test questions from Week 1 (FR / EN / AR)
- [ ] Check: Arabic answers display right-to-left? Sources open? Timing shown?
- [ ] Take **screenshots** for your README

## Day 4 – Language detection
- [ ] Test `detect_language()` in a Python shell with 10 sentences (short ones too!)
- [ ] Find a case where it is wrong (very short questions often are) and write it in `notes/week2.md`
- [ ] Bonus: add a language selector to the page so the user can force FR / EN / AR

## Day 5 – Improve the answer quality
- [ ] Ask questions whose answer is NOT in your documents (e.g. "price of a flight to Tokyo")
      → does the AI say "I don't know", or does it invent? Note it.
- [ ] Ask the Aizu application-period question → does the AI invent dates when retrieval fails?
- [ ] Adjust `SYSTEM_PROMPT` in `src/llm.py` and compare before/after

## Day 6 – Your own feature (pick ONE)
- [ ] **Chat history**: keep the last 3 questions so follow-up questions work
- [ ] **Feedback buttons** 👍/👎 under each answer, saved to a `feedback.csv` file
- [ ] **Filter by country**: only search France documents or only Japan documents
      (hint: add a `country` field in the metadata in `ingest.py`, use `where=` in `col.query`)

## Day 7 – Clean up and publish
- [ ] Update README (screenshots, how to run the web app)
- [ ] Tick Week 2 in the README roadmap
- [ ] Commit + push, e.g. `feat: add FastAPI backend and chat interface`
- [ ] Post a short demo video or GIF on LinkedIn

---

## How to install this update
Copy these files from the zip into your project, replacing the old ones when asked:

| File | New / Updated |
|------|---------------|
| `src/lang.py` | new |
| `src/rag.py` | new |
| `src/api.py` | new |
| `static/index.html` | new |
| `tests/test_lang.py` | new |
| `tests/test_api.py` | new |
| `src/llm.py` | updated (answers in the detected language, temperature 0) |
| `src/ask.py` | updated (uses `rag.py`, shows language and timing) |
| `requirements.txt` | updated (fastapi, uvicorn, langdetect, httpx) |
| `README.md` | updated |
| `WEEK2.md` | new (this file) |

⚠️ Do NOT replace your `.env`, `data/` or `notes/` folders.

## Words to know by Sunday
REST API · endpoint · JSON · request / response · status code · FastAPI · Pydantic ·
uvicorn · frontend / backend · fetch() · RTL (right-to-left)
