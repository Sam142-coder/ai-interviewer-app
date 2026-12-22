import requests

from utils.config import (
    BEYOND_PRESENCE_API_KEY,
    BEYOND_PRESENCE_AVATAR_ID,
)


class BeyondPresenceNotConfiguredError(RuntimeError):
    pass


API_BASE_URL = "https://api.bey.dev"


def _headers() -> dict:
    if not BEYOND_PRESENCE_API_KEY:
        raise BeyondPresenceNotConfiguredError(
            "Beyond Presence video mode is not configured. Add BEYOND_PRESENCE_API_KEY to .env."
        )
    return {"x-api-key": BEYOND_PRESENCE_API_KEY}


def verify_api_key() -> bool:
    try:
        response = requests.get(
            f"{API_BASE_URL}/v1/auth/verify",
            headers=_headers(),
            timeout=30,
        )
        return response.status_code == 204
    except requests.RequestException:
        return False


def is_configured() -> bool:
    return bool(BEYOND_PRESENCE_API_KEY and BEYOND_PRESENCE_AVATAR_ID)


def create_video_interview_session(
    candidate_name: str,
    job_role: str,
    questions: list[dict],
) -> dict:
    if not is_configured():
        raise BeyondPresenceNotConfiguredError(
            "Beyond Presence video mode needs BEYOND_PRESENCE_API_KEY and "
            "BEYOND_PRESENCE_AVATAR_ID in .env."
        )

    question_list = "\n".join(
        f"{number}. {item['question']}"
        for number, item in enumerate(questions, start=1)
    )

    system_prompt = f"""
You are a professional, fair mock interviewer for {candidate_name}.
The candidate is interviewing for: {job_role}.
Ask exactly these five questions, one at a time:
{question_list}

Rules:
- Introduce yourself briefly and ask question 1 first.
- Wait for the candidate's complete answer before asking the next question.
- Do not score or evaluate the candidate during the call.
- Do not ask unrelated personal or protected-characteristic questions.
- After all five answers, thank the candidate and clearly say that the interview is complete.
- Keep each spoken question concise and easy to understand.
""".strip()

    payload = {
        "name": f"AI Interviewer - {candidate_name[:60]}"[:100],
        "avatar_id": BEYOND_PRESENCE_AVATAR_ID,
        "system_prompt": system_prompt,
        "language": "en-US",
        "greeting": f"Hello {candidate_name}. I am your virtual mock interviewer. I will ask you five interview questions.",
        "max_session_length_minutes": 30,
    }

    try:
        response = requests.post(
            f"{API_BASE_URL}/v1/agents",
            headers=_headers(),
            json=payload,
            timeout=30,
        )
    except requests.RequestException as exc:
        raise RuntimeError("Could not reach Beyond Presence.") from exc

    if response.status_code not in (200, 201):
        try:
            detail = response.json().get("detail", "Unknown Beyond Presence error")
        except Exception:
            detail = "Unknown Beyond Presence error"
        raise RuntimeError(f"Could not create the Beyond Presence interviewer: {detail}")

    agent = response.json()
    agent_id = agent["id"]
    return {
        "agent_id": agent_id,
        "iframe_url": f"https://bey.chat/{agent_id}",
    }


def list_conversations(agent_id: str) -> list[dict]:
    try:
        response = requests.get(
            f"{API_BASE_URL}/v1/conversations",
            headers=_headers(),
            params={"limit": 50},
            timeout=30,
        )
    except requests.RequestException as exc:
        raise RuntimeError("Could not retrieve Beyond Presence conversations.") from exc

    if response.status_code != 200:
        raise RuntimeError("Could not retrieve Beyond Presence conversations.")

    conversations = response.json()
    data = conversations.get("data", []) if isinstance(conversations, dict) else conversations
    return [item for item in data if item.get("agent_id") == agent_id]


def get_conversation_messages(conversation_id: str) -> list[dict]:
    try:
        response = requests.get(
            f"{API_BASE_URL}/v1/conversations/{conversation_id}/messages",
            headers=_headers(),
            timeout=30,
        )
    except requests.RequestException as exc:
        raise RuntimeError("Could not retrieve Beyond Presence transcript.") from exc

    if response.status_code != 200:
        raise RuntimeError("Could not retrieve Beyond Presence transcript.")

    messages = response.json()
    if isinstance(messages, dict):
        return messages.get("data", [])
    return messages


def get_latest_user_answers(agent_id: str) -> list[str]:
    conversations = list_conversations(agent_id)
    if not conversations:
        return []

    latest = conversations[0]
    messages = get_conversation_messages(latest["id"])
    return [
        item["message"].strip()
        for item in messages
        if item.get("sender") == "user" and item.get("message", "").strip()
    ]


def end_video_interview_session(session_id: str) -> None:
    raise NotImplementedError(
        "Managed-agent iframe sessions end when the candidate closes or finishes the call."
    )
