"""Turn PDF tables into sentences, so each value stays next to its column title.

Plain text extraction flattens a table: "15/01/2026" ends up far from "I submit my file",
and the LLM then guesses what the date means. Here each row becomes one passage:
"Level: Master; I submit my file before: 15/01/2026; ..."
"""
import re
from pathlib import Path

import pdfplumber

ARABIC = re.compile(r"[\u0600-\u06FF\uFB50-\uFDFF\uFE70-\uFEFF]")
SECTION = re.compile(r"^\d{1,2}\.\s+[A-ZÀ-Ý][^.]{2,80}$")       # "7. Admission Procedures"
MAX_TITLE = 120         # a longer "column title" is really a paragraph in a box
MAX_GROUP = 550         # characters: short rows of a table are grouped up to this size


def _grid(table) -> list[list[str]]:
    """Return the table as rows of text, copying merged cells into every slot they cover."""
    texts = {}
    for row, values in zip(table.rows, table.extract()):
        for box, value in zip(row.cells, values):
            if box:
                texts[box] = " ".join((value or "").split())
    lefts = sorted({box[0] for box in texts})
    tops = sorted({box[1] for box in texts})

    def at(x: float, y: float) -> str:
        for (x0, top, x1, bottom), text in texts.items():
            if x0 <= x < x1 and top <= y < bottom:
                return text
        return ""

    return [[at(x + 0.5, y + 0.5) for x in lefts] for y in tops]


def rows_to_text(grid: list[list[str]], title: str) -> list[str]:
    """Return passages of one or more rows, or [] if the first row has no usable titles."""
    if len(grid) < 2 or len(set(grid[0])) < 2:
        return []
    header = grid[0]
    if any(not h or h.isdigit() or len(h) > MAX_TITLE for h in header):
        return []                       # layout box, or a table continued from another page
    if any(ARABIC.search(cell) for row in grid for cell in row):
        return []                       # Arabic is extracted in reverse order: unusable

    # Two-level titles: "Degree" above "Master's" / "Doctoral" -> "Degree (Master's)"
    rows = grid[1:]
    while rows and any(value == name for name, value in zip(header, rows[0])):
        header = [name if value in ("", name) else f"{name} ({value})"
                  for name, value in zip(header, rows[0])]
        rows = rows[1:]

    passages = []
    for row in rows:
        parts, used = [], []
        for name, value in zip(header, row):
            if not value or (name, value) in used:
                continue
            used.append((name, value))
            parts.append(f"{name}: {value}")
        if len(parts) < 2:
            continue
        line = "; ".join(parts)
        # Keep short rows together, so a question finds both intakes and not just one
        if passages and len(passages[-1]) + len(line) < MAX_GROUP:
            passages[-1] += "\n" + line
        else:
            passages.append(f"{title} | {line}")
    return passages


def _headings(lines: list[str], section: str) -> tuple[str, str]:
    """Return (label for a table, current section) from the lines of text above it.

    "Deadline" alone is ambiguous, so the label joins the numbered section title and the
    line just above the table: "7. Admission Procedures > (2) Deadline".
    """
    for line in lines:
        if SECTION.match(line):
            section = line[:MAX_TITLE]
    nearest = lines[-1][:MAX_TITLE] if lines else ""
    if nearest == section or nearest[:1].islower():     # lowercase: middle of a sentence
        nearest = ""
    return " > ".join(part for part in (section, nearest) if part), section


def _lines_above(page, table) -> list[str]:
    left, top, right, _ = page.bbox
    if table.bbox[1] - top < 1:
        return []
    text = page.crop((left, top, right, table.bbox[1])).extract_text() or ""
    return [line.strip() for line in text.splitlines() if line.strip()]


def extract_tables(path: Path) -> dict[int, list[str]]:
    """Return {page number: [table passages]} for a PDF."""
    title = path.stem.replace("_", " ")
    found, section = {}, ""
    with pdfplumber.open(path) as pdf:
        for number, page in enumerate(pdf.pages, start=1):
            rows = []
            for table in page.find_tables():
                label, section = _headings(_lines_above(page, table), section)
                rows += rows_to_text(_grid(table), f"{title} | {label}" if label else title)
            for line in (page.extract_text() or "").splitlines():   # may continue on the next page
                if SECTION.match(line.strip()):
                    section = line.strip()[:MAX_TITLE]
            if rows:
                found[number] = rows
    return found
