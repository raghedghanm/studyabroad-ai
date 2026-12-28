"""API tests. The real database and LLM are replaced by fakes, so tests run in milliseconds."""
from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from src import rag
from src.api import app

FAKE_HITS = [{"text": "Applicants must be born on or after April 2, 1992.",
              "source": "mext_2027_research_guidelines_en.pdf", "page": 1, "score": 0.87}]


@pytest.fixture(autouse=True)
def fake_pipeline(monkeypatch):
    monkeypatch.setattr(rag, "_retrieve", lambda q, k: FAKE_HITS[:k])
    monkeypatch.setattr(rag, "_generate",
                        lambda q, hits, lang: f"[{lang}] Born on or after April 2, 1992 "
                                              f"[{hits[0]['source']}, p.1]")


client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200 and r.json()["status"] == "ok"


def test_ask_returns_answer_and_sources():
    r = client.post("/ask", json={"question": "What is the age limit for MEXT?"})
    data = r.json()
    assert r.status_code == 200
    assert data["language"] == "en"
    assert "1992" in data["answer"] and data["passed_dates"] == []
    assert data["sources"][0]["source"].startswith("mext")


def test_ask_without_llm():
    r = client.post("/ask", json={"question": "Âge limite pour la bourse MEXT ?", "use_llm": False})
    data = r.json()
    assert data["answer"] is None and data["language"] == "fr"


def test_question_too_short_is_rejected():
    assert client.post("/ask", json={"question": "hi"}).status_code == 422


def test_home_page_served():
    r = client.get("/")
    assert r.status_code == 200 and "StudyAbroad AI" in r.text


def test_chosen_language_overrides_detection():
    r = client.post("/ask", json={"question": "frais de dossier", "lang": "fr"})
    assert r.json()["language"] == "fr" and r.json()["answer"].startswith("[fr]")


def test_unsupported_language_is_rejected():
    assert client.post("/ask", json={"question": "Age limit?", "lang": "xx"}).status_code == 422


def test_passed_dates_are_reported(monkeypatch):
    yesterday = date.today() - timedelta(days=1)
    monkeypatch.setattr(rag, "_generate", lambda q, hits, lang: f"Before {yesterday:%d/%m/%Y}")
    data = client.post("/ask", json={"question": "What is the deadline?"}).json()
    assert data["passed_dates"] == [yesterday.isoformat()]
