# Week 1 – Build the RAG core 🛠️

**Goal by Sunday:** type a question in the terminal and get an answer built from official
documents, with sources. About 2–3 hours a day.

---

  ## Step 1 – Setup + learn the basics
- [ ] Install **Python 3.11+**, **VS Code**, **Git**
- [ ] Create the GitHub repository `studyabroad-ai` (public) and push this starter code
- [ ] Create the virtual environment and run `pip install -r requirements.txt`
- [ ] Run the tests: `python -m pytest -q` (6 tests should pass)
- [ ] Learn: what is RAG? What are embeddings? (search "RAG explained" and "sentence embeddings")

## Step 2 – Collect documents (10–20 PDFs)
Put them in `data/raw/`. Name them clearly, e.g. `campusfrance_tuto_master_2026.pdf`.
Only public, official documents. Mix languages.

Suggested sources (download the PDFs yourself):
- **Campus France Tunisie** – tutorials and calendar (tunisie.campusfrance.org)
  - "Tutoriel parcours" (Master 1/Master 2)
  - "Tutoriel candidat" (account creation)
  - "Tutoriel « Je suis accepté »"
  - Calendar of procedures
- **MEXT scholarship** (studyinjapan.go.jp → MEXT Scholarship → Embassy Recommendation)
  - Application Guidelines for Research Students (English)
- **University admission guides** you already know, e.g. University of Aizu master's guide for
  applicants residing outside Japan (u-aizu.ac.jp/en/admissions/)
- **France-Visas / Études en France** FAQ pages → save as PDF from the browser (Ctrl+P → Save as PDF)
- Optional: 1–2 documents in **Arabic** to test multilingual search

## Step 3 – Understand and test chunking
- [ ] Read `src/chunking.py` line by line
- [ ] Open a Python shell and try it:
  ```python
  from src.chunking import chunk_text
  chunks = chunk_text(open("some_text.txt", encoding="utf-8").read(), 800, 150)
  print(len(chunks)); print(chunks[0])
  ```
- [ ] Try CHUNK_SIZE 400 vs 800 vs 1200: which chunks look more meaningful?

## Step 4 – Build the vector database
- [ ] `python -m src.ingest --reset` (the first run downloads the embedding model, ~470 MB)
- [ ] Note how many pages and chunks you get
- [ ] Learn: what is cosine similarity? What does a vector database do?

## Step 5 – Retrieval
- [ ] Ask 10 questions with `--no-llm` and check the passages:
  ```bash
  python -m src.ask --no-llm "Quels documents faut-il pour Campus France ?"
  python -m src.ask --no-llm "MEXT research student age limit"
  python -m src.ask --no-llm "ما هي شروط منحة الحكومة اليابانية؟"
  ```
- [ ] Write them down in a file `notes/retrieval_tests.md`: question, was the right passage found? (yes/no)

## Step 6 – Add the LLM
- [ ] Install **Ollama** and run `ollama pull llama3.2` (free, runs on your PC)
      – or put an API key in `.env` with `LLM_PROVIDER=openai`
- [ ] Ask the same 10 questions without `--no-llm`
- [ ] Check: does the answer cite sources? Does it invent things? Does it answer in the right language?
- [ ] Improve `SYSTEM_PROMPT` in `src/llm.py` if needed

## Step 7 – Clean up and publish
- [ ] Update the README (what you built, a screenshot of the terminal)
- [ ] Commit with clear messages, e.g. `feat: add ingestion pipeline`, `test: add chunking tests`
- [ ] Push to GitHub
- [ ] Write 3 lines in `notes/week1.md`: what worked, what didn't, what you learned

---

## ✅ End-of-week checklist
- [ ] Repository public on GitHub with README
- [ ] 10+ official documents indexed
- [ ] Questions in French, English and Arabic return relevant passages
- [ ] Answers cite `[source, p.X]`
- [ ] Tests pass

## Words to know by Sunday
RAG · embedding · vector database · chunking · overlap · cosine similarity · top-k ·
prompt · hallucination · context window
