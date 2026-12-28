import hashlib

from src.ingest import load_verified
from src.tables import _headings, rows_to_text


def test_each_value_keeps_its_column_title():
    grid = [["Level", "Submit before", "Interview before"],
            ["Bachelor 1", "10/12/2025", "15/03/2026"],
            ["Master", "15/01/2026", "15/03/2026"]]
    rows = rows_to_text(grid, "Calendar")
    assert rows == ["Calendar | Level: Bachelor 1; Submit before: 10/12/2025; Interview before: 15/03/2026\n"
                    "Level: Master; Submit before: 15/01/2026; Interview before: 15/03/2026"]


def test_two_level_titles_are_joined():
    grid = [["Major", "Degree", "Degree"], ["Major", "Master's", "Doctoral"], ["Physics", "Yes", "No"]]
    assert rows_to_text(grid, "T") == ["T | Major: Physics; Degree (Master's): Yes; Degree (Doctoral): No"]


def test_tables_without_clear_titles_are_skipped():
    assert rows_to_text([["", "NOTICE"], ["a", "b"]], "T") == []
    assert rows_to_text([["6", "Letter"], ["7", "Photo"]], "T") == []


def test_verified_text_is_ignored_when_pdf_changes(tmp_path):
    pdf = tmp_path / "cal.pdf"
    pdf.write_bytes(b"version 1")
    digest = hashlib.sha256(b"version 1").hexdigest()
    (tmp_path / "cal.p2.txt").write_text(f"sha256: {digest}\nRow A\n\nRow B\n", encoding="utf-8")
    assert load_verified(pdf, tmp_path) == {2: ["Row A", "Row B"]}
    pdf.write_bytes(b"version 2")
    assert load_verified(pdf, tmp_path) == {}


def test_table_label_includes_its_section():
    lines = ["7. Admission Procedures", "(1) Documents", "(2) Deadline"]
    assert _headings(lines, "")[0] == "7. Admission Procedures > (2) Deadline"
    assert _headings(["(1) Dates"], "9. Screening")[0] == "9. Screening > (1) Dates"


def test_long_rows_get_their_own_passage():
    grid = [["Item", "Description"], ["A", "x" * 400], ["B", "y" * 400]]
    assert len(rows_to_text(grid, "T")) == 2
