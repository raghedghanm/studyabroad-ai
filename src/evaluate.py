"""Measure the assistant on a fixed set of questions, and compare search modes.

Run:  python -m src.evaluate --no-llm                   (retrieval only, fast)
      python -m src.evaluate                            (retrieval + answers, needs Ollama)
      python -m src.evaluate --modes semantic hybrid -k 4
      python -m src.evaluate --report notes/my_test.md  (do not replace the last report)

Questions live in eval/questions.jsonl, one JSON object per line:
  question             the question (any language)
  lang, type           for the report (en/fr/ar; date/number/rule/document/not_in_docs)
  must_contain         words/numbers that a GOOD passage contains (in the documents' language)
  answer_must_contain  words/numbers a GOOD answer contains (use numbers: they work in every language)
  unanswerable         true if the answer is NOT in the documents (the app should say it doesn't know)

Results, with every answer, are saved to notes/eval_results.md (or --report)
"""
import argparse
import json
import re
import time
from pathlib import Path

from src import config
from src.bm25 import normalize
from src.rag import answer

ROOT = Path(__file__).resolve().parent.parent
QUESTIONS = ROOT / "eval" / "questions.jsonl"
REPORT = ROOT / "notes" / "eval_results.md"

REFUSALS = [
    # English
    "don't know", "do not know", "not mentioned", "no information", "not in the context",
    "does not contain", "doesn't contain", "cannot find", "can't find", "not provided",
    "not specified", "no mention", "does not provide", "doesn't provide", "does not mention",
    "doesn't mention", "does not specify", "does not include", "not available in the",
    # French
    "je ne sais pas", "pas d'information", "aucune information", "ne contient pas",
    "ne mentionne pas", "pas mentionne", "ne precise pas", "pas precise", "pas dans le contexte",
    "pas trouve d'information",
    # Arabic
    "لا اعرف", "لا أعرف", "لا توجد معلومات", "لا يحتوي", "غير متوفر", "لا تتوفر", "لا املك",
    "لا أملك", "غير مذكور", "لم يذكر", "لا يوجد ذكر", "لا توجد اي معلومات", "لا اجد اي معلومات",
]
# Small models sometimes mix languages: "Je ne know pas"
MIXED_REFUSAL = re.compile(r"\bje ne (?:know|connais) pas\b")


def load_questions(path: Path = QUESTIONS) -> list[dict]:
    lines = path.read_text(encoding="utf-8").splitlines()
    return [json.loads(line) for line in lines if line.strip() and not line.startswith("//")]


def contains_all(text: str, needles: list[str]) -> bool:
    t = normalize(text)
    return all(normalize(n) in t for n in needles)


def is_refusal(text: str) -> bool:
    t = normalize(text.replace("’", "'"))
    return any(normalize(r) in t for r in REFUSALS) or bool(MIXED_REFUSAL.search(t))


def score_one(item: dict, res: dict) -> dict:
    passages = "\n".join(h["text"] for h in res["sources"])
    ans = res["answer"] or ""
    out = {"retrieval": None, "answer": None, "hallucinated": bool(res["unsupported_numbers"])}
    if item.get("unanswerable"):
        # "I don't know, but maybe 1 January" is not a real refusal
        out["answer"] = (is_refusal(ans) and not out["hallucinated"]
                         if res["answer"] is not None else None)
    else:
        out["retrieval"] = contains_all(passages, item["must_contain"])
        expected = item.get("answer_must_contain", item["must_contain"])
        if res["answer"] is not None and expected:      # empty list = check by hand
            # A right number that is not in the passages is a lucky guess, not an answer
            guessed = set(expected) & set(res["unsupported_numbers"])
            out["answer"] = contains_all(ans, expected) and not guessed
    return out


def pct(values: list) -> str:
    vals = [v for v in values if v is not None]
    if not vals:
        return "-"
    return f"{100 * sum(vals) / len(vals):.0f}% ({sum(vals)}/{len(vals)})"


def mark(v) -> str:
    return "-" if v is None else ("✅" if v else "❌")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--modes", nargs="+", default=["semantic", "hybrid"],
                        choices=["semantic", "keyword", "hybrid"])
    parser.add_argument("-k", type=int, default=config.TOP_K)
    parser.add_argument("--no-llm", action="store_true", help="evaluate retrieval only")
    parser.add_argument("--report", type=Path, default=REPORT, help="where to save the report")
    args = parser.parse_args()

    items = load_questions()
    results = {m: [] for m in args.modes}
    for mode in args.modes:
        print(f"\n=== mode: {mode} ===")
        for i, item in enumerate(items, 1):
            t = time.perf_counter()
            res = answer(item["question"], args.k, use_llm=not args.no_llm, mode=mode)
            s = score_one(item, res)
            s["text"], s["bad"] = res["answer"], res["unsupported_numbers"]
            s["seconds"] = time.perf_counter() - t
            s["top_source"] = (f"{res['sources'][0]['source']} p.{res['sources'][0]['page']}"
                               if res["sources"] else "-")
            results[mode].append(s)
            print(f"{i:2}. retrieval {mark(s['retrieval'])}  answer {mark(s['answer'])}  "
                  f"{'[numbers not in sources] ' if s['hallucinated'] else ''}"
                  f"{item['question'][:60]}")

    # ---------- report ----------
    model = {"ollama": config.OLLAMA_MODEL, "openai": config.OPENAI_MODEL}.get(
        config.LLM_PROVIDER.lower(), config.LLM_PROVIDER)
    lines = ["# Evaluation results", "",
             f"{len(items)} questions · k={args.k} · LLM: {'off' if args.no_llm else model}",
             "", "| Mode | Retrieval hit@k | Answer correct | Answers with invented numbers |",
             "|---|---|---|---|"]
    for mode in args.modes:
        r = results[mode]
        halluc = "-" if args.no_llm else pct([x["hallucinated"] for x in r])
        lines.append(f"| {mode} | {pct([x['retrieval'] for x in r])} | "
                     f"{pct([x['answer'] for x in r])} | {halluc} |")

    lines += ["", "## Per question", "",
              "| # | Lang | Type | Question | " +
              " | ".join(f"{m} retrieval | {m} answer" for m in args.modes) + " |",
              "|---|---|---|---|" + "---|---|" * len(args.modes)]
    for i, item in enumerate(items):
        cells = " | ".join(f"{mark(results[m][i]['retrieval'])} | {mark(results[m][i]['answer'])}"
                           for m in args.modes)
        q = item["question"].replace("|", "/")
        lines.append(f"| {i + 1} | {item.get('lang', '')} | {item.get('type', '')} | {q} | {cells} |")

    summary = lines[:4 + 2 + len(args.modes)]
    if not args.no_llm:                         # keep the answers, to check the marks by hand
        lines += ["", "## Answers"]
        for i, item in enumerate(items):
            lines += ["", f"### {i + 1}. {item['question']}"]
            for m in args.modes:
                s = results[m][i]
                bad = f" · numbers not in sources: {', '.join(s['bad'])}" if s["bad"] else ""
                quote = "\n".join("> " + x for x in (s["text"] or "").splitlines())
                lines += ["", f"**{m}** {mark(s['answer'])}{bad}", "", quote]

    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n" + "\n".join(summary))
    print(f"\nFull report saved to {args.report}")


if __name__ == "__main__":
    main()
