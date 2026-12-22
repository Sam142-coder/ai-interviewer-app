from services import beyond_presence


def test_get_latest_user_answers_filters_avatar_messages(monkeypatch):
    monkeypatch.setattr(
        beyond_presence,
        "list_conversations",
        lambda _agent_id: [{"id": "conversation-1", "agent_id": "agent-1"}],
    )
    monkeypatch.setattr(
        beyond_presence,
        "get_conversation_messages",
        lambda _conversation_id: [
            {"sender": "ai", "message": "Tell me about yourself."},
            {"sender": "user", "message": "I am a software developer."},
            {"sender": "ai", "message": "Thanks."},
            {"sender": "user", "message": "  I also enjoy testing.  "},
        ],
    )

    answers = beyond_presence.get_latest_user_answers("agent-1")

    assert answers == [
        "I am a software developer.",
        "I also enjoy testing.",
    ]
