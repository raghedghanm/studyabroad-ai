"""Scoring logic of the evaluation script (no database or LLM needed)."""
from src.evaluate import is_refusal, load_questions, score_one


def res(answer, passage="Application period: April 2 - April 16, 2027", bad=()):
    return {"answer": answer, "sources": [{"text": passage}], "unsupported_numbers": list(bad)}


def test_question_file_is_valid():
    items = load_questions()
    assert len(items) == 20
    assert all("question" in q for q in items)


def test_good_retrieval_and_answer():
    item = {"must_contain": ["april", "16"], "answer_must_contain": ["16"]}
    assert score_one(item, res("From 2 to 16 April 2027")) == \
        {"retrieval": True, "answer": True, "hallucinated": False}


def test_wrong_answer():
    item = {"must_contain": ["april", "16"], "answer_must_contain": ["16"]}
    assert score_one(item, res("In March"))["answer"] is False


def test_refusals_in_three_languages():
    assert is_refusal("I don't know, please check the official website.")
    assert is_refusal("Je ne sais pas.")
    assert is_refusal("لا أعرف، تحقق من الموقع الرسمي.")
    assert not is_refusal("The deadline is 16 April.")


def test_unanswerable_question():
    item = {"unanswerable": True}
    assert score_one(item, res("Je ne sais pas."))["answer"] is True
    assert score_one(item, res("The deadline is 1 January."))["answer"] is False
