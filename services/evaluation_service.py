def calculate_final_score(answer_records: list[dict]) -> dict:
    if not answer_records:
        raise ValueError("No interview answers are available.")

    scores = [float(item["score"])
              for item in answer_records if "score" in item]
    if not scores:
        raise ValueError("No interview scores are available.")

    overall = round((sum(scores) / (len(scores) * 10)) * 100, 1)

    strengths: list[str] = []
    improvements: list[str] = []
    for item in answer_records:
        strengths.extend(item.get("strengths", []))
        improvements.extend(item.get("improvements", []))

    return {
        "overall_score": overall,
        "strengths": list(dict.fromkeys(strengths))[:6],
        "improvements": list(dict.fromkeys(improvements))[:6],
        "summary": f"Your mock interview score for this role is {overall}/100.",
    }
