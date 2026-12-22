def create_answer_record(question: dict, answer: str) -> dict:
    cleaned = answer.strip()
    if not cleaned:
        raise ValueError("Please enter an answer before continuing.")

    return {
        "question": question["question"],
        "topic": question.get("topic", "General"),
        "answer": cleaned,
    }


def interview_is_complete(current_index: int, total_questions: int) -> bool:
    return current_index >= total_questions
