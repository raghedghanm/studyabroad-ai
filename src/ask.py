"""Ask a question from the terminal.

Run:  python -m src.ask "Quelle est la date limite Campus France pour un master ?"
      python -m src.ask --no-llm "MEXT research student age limit"     (retrieval only)
      python -m src.ask --mode semantic --no-llm "Aizu application period"   (compare modes)
"""
import argparse

from src.rag import answer


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("question")
    parser.add_argument("-k", type=int, default=4, help="number of passages to retrieve")
    parser.add_argument("--no-llm", action="store_true", help="only show retrieved passages")
    parser.add_argument("--mode", default="hybrid", choices=["hybrid", "semantic", "keyword"])
    parser.add_argument("--lang", choices=["fr", "en", "ar"],
                        help="answer language (default: the question's language)")
    args = parser.parse_args()

    res = answer(args.question, args.k, use_llm=not args.no_llm, mode=args.mode,
                 lang=args.lang)

    print(f"\nLanguage: {res['language']}   |   search mode: {res['mode']}")
    print("\n=== Retrieved passages ===")
    for i, h in enumerate(res["sources"], 1):
        preview = h["text"][:200].replace("\n", " ")
        print(f"{i}. [{h['source']}, p.{h['page']}] score={h['score']} "
              f"found_by={h.get('found_by', '-')}\n   {preview}...")

    if res["answer"]:
        print("\n=== Answer ===")
        print(res["answer"])
    if res["passed_dates"]:
        print("\nWARNING: already passed:", ", ".join(d.strftime("%d/%m/%Y") for d in res["passed_dates"]),
              "- check the official website for the current calendar.")
    for w in res["warnings"]:
        print(f"\n[!] {w}")
    print(f"\n(retrieval {res['timing_ms']['retrieval']} ms, "
          f"generation {res['timing_ms']['generation']} ms)")


if __name__ == "__main__":
    main()
