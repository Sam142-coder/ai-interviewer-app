from services.evaluation_service import calculate_final_score


def test_final_score():
    records = [
        {"score": 8, "strengths": ["Clear"], "improvements": ["More detail"]},
        {"score": 6, "strengths": ["Relevant"], "improvements": ["Explain steps"]},
    ]
    result = calculate_final_score(records)
    assert result["overall_score"] == 70.0
