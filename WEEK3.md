# Week 3 – Hybrid search, anti-hallucination check, evaluation

**Goal:** measure the assistant with numbers, then improve it, and prove the improvement.

| Problem found in Weeks 1–2 | Week 3 fix |
|---|---|
| Experiment 1: Aizu dates found in the wrong pages (semantic search is weak on exact words and numbers) | **Hybrid search**: BM25 keywords + embeddings, merged with Reciprocal Rank Fusion |
| Experiment 2: Arabic answer said "30 years" (invented) | **Stricter prompt** + **number check**: every number in the answer must exist in the sources |
| "It works" is not a proof | **Evaluation script** on 20 fixed questions, semantic vs hybrid |

## New and changed files

| File | What it does |
|---|---|
| `src/bm25.py` 🆕 | Keyword search (BM25) and rank fusion, pure Python |
| `src/verify.py` 🆕 | Finds numbers in the answer that are not in the sources |
| `src/evaluate.py` 🆕 | Runs the 20 questions and writes `notes/eval_results.md` |
| `eval/questions.jsonl` 🆕 | The 20 test questions with what a good passage/answer must contain |
| `src/retrieve.py` 🔁 | 3 modes: `hybrid` (default), `semantic`, `keyword` |
| `src/rag.py` 🔁 | Adds `mode`, `warnings`, `unsupported_numbers` |
| `src/llm.py` 🔁 | Stricter rules for dates and numbers |
| `src/api.py` 🔁 | `/ask` accepts `"mode"` and returns `"warnings"` |
| `src/ask.py` 🔁 | `--mode` option, prints warnings |
| `tests/test_bm25.py`, `tests/test_verify.py`, `tests/test_evaluate.py` 🆕, `tests/test_api.py` 🔁 | 34 tests in total |

No new library to install.

## Day by day

### Day 1 – Install and test (30 min)
1. Copy the files into your project (Replace when Windows asks).
2. `python -m pytest -q` → **34 passed**

### Day 2 – Check the question set (1 h)
Open `eval/questions.jsonl`. For each line, open the PDF and check that the words in
`must_contain` really appear in the right passage **exactly** (e.g. "April" + "16" for the
Aizu dates). Fix them if your PDF writes it differently. If you don't have a document, replace
the question with one from your PDFs.

### Day 3 – Measure (30 min)
```powershell
python -m src.evaluate --no-llm      # retrieval only, about 1 minute
python -m src.evaluate               # with Ollama answers, a few minutes
```
The result is saved in `notes/eval_results.md`. Example of what you will see:

| Mode | Retrieval hit@k | Answer correct | Answers with invented numbers |
|---|---|---|---|
| semantic | 61% (11/18) | 55% (11/20) | 15% (3/20) |
| hybrid | 83% (15/18) | 75% (15/20) | 5% (1/20) |

*(These numbers are only an example: yours will be different. Report your real ones.)*

### Day 4 – Understand the failures (1 h)
For each ❌, run the question by hand and compare the modes:
```powershell
python -m src.ask --no-llm --mode semantic "When are the Aizu master's admission results announced?"
python -m src.ask --no-llm --mode hybrid   "When are the Aizu master's admission results announced?"
```
`found_by` shows whether each passage came from `semantic`, `keyword` or `both`.
Write what you learn in `notes/week3_findings.md`.

### Day 5 – Try one improvement and measure again
Change **one** thing at a time, then re-run `python -m src.evaluate`:
- `TOP_K=6` in `.env`
- `CHUNK_SIZE=500` in `.env`, then `python -m src.ingest --reset`
- a bigger model: `ollama pull qwen2.5:3b`, then `OLLAMA_MODEL=qwen2.5:3b`

Keep what improves the score.

### Day 6 – README + GitHub
Add your real results table to the README (section "Evaluation"), then:
```powershell
git add .
git commit -m "Week 3: hybrid search (BM25 + embeddings), number check, evaluation script"
git push
```

## Notes
- After `python -m src.ingest`, **restart** the app/script: the keyword index is built once at startup.
- The number check is simple on purpose: it can miss errors (a wrong word) and can flag a
  correct number written differently (e.g. "two" vs "2"). Say this honestly in the README.
- Your web page does not show `warnings` yet. The API already returns them (see `/docs`).
