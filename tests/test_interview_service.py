import pytest

from services.interview_service import create_answer_record, interview_is_complete


def test_answer_record():
    question = {"question": "What is Python?", "topic": "Python"}
    result = create_answer_record(question, "  Python is a programming language. ")
    assert result["answer"] == "Python is a programming language."
    assert result["topic"] == "Python"


def test_blank_answer_rejected():
    with pytest.raises(ValueError):
        create_answer_record({"question": "Explain SQL"}, "  ")


def test_interview_completion():
    assert interview_is_complete(5, 5)
    assert not interview_is_complete(2, 5)
