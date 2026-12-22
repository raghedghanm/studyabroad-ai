"""Ask a question from the terminal.

Run:  python -m src.ask "Quelle est la date limite Campus France pour un master ?"
      python -m src.ask --no-llm "MEXT research student age limit"   (retrieval only)
"""
import argparse

from src.llm import generate
from src.retrieve import retrieve


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("question")
    parser.add_argument("-k", type=int, default=4, help="number of passages to retrieve")
    parser.add_argument("--no-llm", action="store_true", help="only show retrieved passages")
    args = parser.parse_args()

    hits = retrieve(args.question, args.k)

    print("\n=== Retrieved passages ===")
    for i, h in enumerate(hits, 1):
        preview = h["text"][:200].replace("\n", " ")
        print(f"{i}. [{h['source']}, p.{h['page']}] score={h['score']}\n   {preview}...")

    if not args.no_llm:
        print("\n=== Answer ===")
        print(generate(args.question, hits))


if __name__ == "__main__":
    main()
