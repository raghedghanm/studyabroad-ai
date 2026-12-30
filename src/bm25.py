"""Keyword search (BM25) and rank fusion, in pure Python (no extra library).

Why: embeddings understand *meaning* but are weak on exact words and numbers
("April", "2027", "TOEIC 500"). BM25 is the classic keyword ranking used by search
engines. Combining both = "hybrid search".
"""
import math
import re
import unicodedata
from collections import Counter

ARABIC_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")

STOPWORDS = set("""
a an the of to in on for and or is are was were be by with at from as that this it its what
which who when where how do does did can i my me you your we our they their there about
le la les un une des de du d l et ou est sont en au aux pour par sur dans avec ce cette ces
qui que quoi quel quelle quels quelles comment quand combien faut il elle je mon ma mes ne pas
في من على إلى الى عن ما ماذا متى كيف هل هو هي هذا هذه التي الذي و أو او مع كم لل ال
""".split())


def normalize(text: str) -> str:
    """Lowercase, remove accents and Arabic diacritics, convert Arabic digits to 0-9."""
    text = text.translate(ARABIC_DIGITS).lower()
    text = unicodedata.normalize("NFKD", text)
    return "".join(c for c in text if not unicodedata.combining(c))


def tokenize(text: str) -> list[str]:
    return [t for t in re.findall(r"\w+", normalize(text)) if t not in STOPWORDS]


class BM25:
    """Okapi BM25. k1 controls word-frequency saturation, b controls length normalisation."""

    def __init__(self, documents: list[str], k1: float = 1.5, b: float = 0.75):
        self.k1, self.b = k1, b
        self.docs = [Counter(tokenize(d)) for d in documents]
        self.lengths = [sum(d.values()) for d in self.docs]
        self.avg_len = (sum(self.lengths) / len(self.lengths)) if self.docs else 0.0
        df = Counter(term for d in self.docs for term in d)
        n = len(self.docs)
        self.idf = {t: math.log(1 + (n - f + 0.5) / (f + 0.5)) for t, f in df.items()}

    def scores(self, query: str) -> list[float]:
        terms = tokenize(query)
        out = []
        for doc, length in zip(self.docs, self.lengths):
            s = 0.0
            for t in terms:
                tf = doc.get(t, 0)
                if tf:
                    denom = tf + self.k1 * (1 - self.b + self.b * length / (self.avg_len or 1))
                    s += self.idf[t] * tf * (self.k1 + 1) / denom
            out.append(s)
        return out

    def top(self, query: str, n: int) -> list[int]:
        """Indexes of the n best documents (only those with a score > 0)."""
        sc = self.scores(query)
        best = sorted(range(len(sc)), key=lambda i: sc[i], reverse=True)[:n]
        return [i for i in best if sc[i] > 0]


def rrf_fuse(rankings: list[list[str]], c: int = 60,
             weights: list[float] | None = None) -> list[tuple[str, float]]:
    """Reciprocal Rank Fusion: merge several ranked lists of ids.

    Each id gets sum(weight / (c + rank)). Items ranked high in BOTH lists win.
    A smaller c gives more importance to the first results of each list.
    """
    scores: dict[str, float] = {}
    for ranking, weight in zip(rankings, weights or [1.0] * len(rankings)):
        for rank, item in enumerate(ranking, start=1):
            scores[item] = scores.get(item, 0.0) + weight / (c + rank)
    return sorted(scores.items(), key=lambda x: x[1], reverse=True)
