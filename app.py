import time
from html import escape

import streamlit as st

from landing_page import render_landing_page
from auth_page import render_login_page, render_signup_page

view_param = st.query_params.get("view")

if view_param == "demo":
    st.session_state.app_view = "dashboard"
    st.session_state.demo_mode = True
elif view_param == "dashboard":
    st.session_state.app_view = "dashboard"
elif view_param == "login":
    st.session_state.app_view = "login"
elif view_param == "signup":
    st.session_state.app_view = "signup"
elif view_param == "logout":
    st.session_state.auth_user = None
    st.session_state.demo_mode = False
    st.session_state.app_view = "landing"
    st.query_params.clear()
elif view_param in (None, "landing"):
    st.session_state.app_view = "landing"

app_view = st.session_state.get("app_view", "landing")

if app_view == "landing":
    render_landing_page()
    st.stop()

if app_view == "login":
    render_login_page()
    st.stop()

if app_view == "signup":
    render_signup_page()
    st.stop()

if app_view == "dashboard":
    if not st.session_state.get("demo_mode") and not st.session_state.get("auth_user"):
        st.session_state.app_view = "login"
        st.query_params["view"] = "login"
        render_login_page()
        st.stop()

from services.pdf_service import extract_resume_text
from services.groq_service import analyze_resume, generate_questions, evaluate_answer
from services.interview_service import create_answer_record
from services.evaluation_service import calculate_final_score
from services.beyond_presence import (
    create_video_interview_session,
    get_latest_user_answers,
    BeyondPresenceNotConfiguredError,
)

st.set_page_config(page_title="IntervAI", page_icon="I", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Manrope:wght@700;800&display=swap');

:root {
    --midnight: #FFFFFF;
    --sidebar: #FFFFFF;
    --surface: #FFFFFF;
    --card: #F8FAFC;
    --border: #E2E8F0;
    --accent: #2563EB;
    --highlight: #2563EB;
    --text: #0F172A;
    --muted: #64748B;
    --success: #16A34A;
}

html, body, [class*="css"] { font-family: 'Inter', 'Segoe UI', sans-serif; }
[data-testid="stAppViewContainer"] {
    background: #FFFFFF;
}
[data-testid="stHeader"] { background: transparent; }
[data-testid="stToolbar"] { right: 1rem; }
[data-testid="stAppDeployButton"] { display: none !important; }
[data-testid="stSidebar"] { display: none; }
[data-testid="stSidebarCollapsedControl"] { display: none; }
.block-container {
  max-width: 1600px;
  width: 100%;
  padding: 1.4rem clamp(20px, 3vw, 48px) 4rem;
}

.intervai-nav {
    display: flex; align-items: center; justify-content: space-between;
    height: 68px; margin-bottom: 28px; padding: 0 4px;
    border-bottom: 1px solid var(--border);
    background: rgba(255,255,255,.96);
}
.brand { display:flex; align-items:center; gap:11px; }
.brand-mark {
    width:38px; height:38px; border-radius:11px;
    display:grid; place-items:center;
    background: linear-gradient(135deg, #60A5FA, #2563EB);
    color:white; font:800 16px 'Manrope', sans-serif;
    box-shadow: 0 8px 24px rgba(37,99,235,.18);
}
.brand-name { font:800 22px 'Manrope', 'Segoe UI', sans-serif; color:var(--text); letter-spacing:-.5px; }
.brand-name span { color:var(--highlight); }
.brand-tag { color:var(--muted); font-size:12px; border-left:1px solid var(--border); padding-left:12px; }
.status-pill { display:flex; align-items:center; gap:8px; color:#475569; font-size:13px; }
.status-dot { width:8px; height:8px; border-radius:50%; background:var(--success); box-shadow:0 0 14px rgba(22,163,74,.35); }

.hero {
    margin-bottom:26px; padding:38px 42px;
    border:1px solid var(--border); border-radius:22px;
    background:linear-gradient(120deg, #F8FAFC, #EFF6FF);
    box-shadow:0 16px 42px rgba(15,23,42,.06);
    position:relative; overflow:hidden;
}
.hero:after { content:""; position:absolute; width:280px; height:280px; border-radius:50%; right:-130px; top:-190px; background:rgba(37,99,235,.10); }
.hero h1 { margin:0 0 10px; color:var(--text); font:800 38px 'Manrope', sans-serif; letter-spacing:-1.4px; }
.hero h1 span { color:var(--highlight); }
.hero p { margin:0; color:var(--muted); font-size:16px; max-width:650px; }

.progress-wrap { display:grid; grid-template-columns:repeat(6,1fr); gap:8px; margin-bottom:24px; }
.progress-step { text-align:center; color:var(--muted); font-size:12px; }
.progress-track { height:5px; border-radius:99px; background:#E2E8F0; margin-bottom:8px; overflow:hidden; }
.progress-track.active { background:var(--accent); box-shadow:0 0 18px rgba(59,130,246,.28); }
.progress-track.done { background:var(--success); }
.progress-step.active-label { color:var(--text); font-weight:700; }

.section-card {
    background:#FFFFFF; border:1px solid var(--border);
    border-radius:18px; padding:24px; margin-bottom:18px;
}
.section-title { color:var(--text); font:800 20px 'Manrope', sans-serif; margin:0 0 18px; }
.section-kicker { color:var(--highlight); font-size:12px; font-weight:800; letter-spacing:.12em; text-transform:uppercase; margin-bottom:7px; }

[data-testid="stTextInput"] input, [data-testid="stTextArea"] textarea {
    background:#FFFFFF !important; color:var(--text) !important;
    border:1px solid var(--border) !important; border-radius:12px !important;
}
[data-testid="stTextInput"] input:focus, [data-testid="stTextArea"] textarea:focus {
    border-color:var(--highlight) !important; box-shadow:0 0 0 2px rgba(96,165,250,.12) !important;
}
[data-testid="stFileUploader"] section { background:#F8FAFC; border:1px dashed var(--border); border-radius:14px; }
[data-testid="stFileUploader"] small, [data-testid="stFileUploader"] span { color:var(--muted) !important; }

.stButton > button {
    background:var(--accent); color:white; border:0; border-radius:11px;
    min-height:46px; font-weight:800; padding:0 22px;
    box-shadow:0 8px 22px rgba(59,130,246,.16);
}
.stButton > button:hover { background:#2563EB; color:white; border:0; transform:translateY(-1px); }
.stButton > button[kind="secondary"] { background:#FFFFFF; color:#334155; border:1px solid var(--border); box-shadow:none; }

[data-testid="stAlert"] { background:#FFFFFF; color:var(--text); border:1px solid var(--border); border-radius:12px; }
[data-testid="stMetric"] { background:#FFFFFF; border:1px solid var(--border); border-radius:16px; padding:18px; }
[data-testid="stMetricLabel"] { color:var(--muted) !important; }
[data-testid="stMetricValue"] { color:var(--text) !important; }
[data-baseweb="radio"] > div { background:var(--surface); }
[data-testid="stExpander"] { background:#FFFFFF; border:1px solid var(--border); border-radius:12px; }
.streamlit-expanderHeader { color:var(--text) !important; }
small, .stCaption { color:var(--muted) !important; }
hr { border-color:var(--border); }

.analysis-summary { background:linear-gradient(135deg,#EFF6FF,#F8FAFC); border-left:3px solid var(--accent); border-radius:12px; padding:16px; color:#334155; }
.mode-card { background:#FFFFFF; border:1px solid var(--border); border-radius:14px; padding:16px; color:#334155; }
.question-card { background:#FFFFFF; border:1px solid var(--border); border-radius:18px; padding:28px; margin-bottom:18px; box-shadow:0 10px 30px rgba(15,23,42,.04); }
.question-number { color:var(--highlight); font-weight:800; font-size:12px; letter-spacing:.10em; text-transform:uppercase; }
.question-text { color:var(--text); font:800 24px 'Manrope', sans-serif; margin:8px 0 16px; }
.result-banner { background:linear-gradient(135deg,#F0FDF4,#F8FAFC); border:1px solid #BBF7D0; border-radius:18px; padding:24px; color:#166534; }
.footer { text-align:center; color:#94A3B8; font-size:12px; padding-top:30px; }

.priya-row { display:flex; align-items:flex-start; gap:12px; margin-bottom:14px; }
.priya-avatar { width:48px; height:48px; border-radius:50%; object-fit:cover; border:2px solid #DBEAFE; box-shadow:0 8px 20px rgba(37,99,235,.12); }
.priya-meta { color:#475569; font-size:12px; font-weight:800; margin:2px 0 7px; }
.typing-bubble { display:inline-flex; align-items:center; gap:5px; min-height:42px; background:#F1F5F9; border:1px solid #E2E8F0; border-radius:4px 14px 14px 14px; padding:10px 14px; color:#64748B; font-size:13px; }
.typing-bubble i { width:6px; height:6px; border-radius:50%; background:#94A3B8; animation:priyaPulse 1s infinite ease-in-out; }
.typing-bubble i:nth-child(2) { animation-delay:.15s; }
.typing-bubble i:nth-child(3) { animation-delay:.30s; }
.top-account { display:flex; justify-content:flex-end; align-items:center; min-height:68px; }
.candidate-chat-card {
  max-width:720px;
  margin:8px auto 34px;
  background:#FFFFFF;
  border:1px solid #D8E2F0;
  border-radius:24px;
  overflow:hidden;
  box-shadow:0 22px 56px rgba(15,23,42,.12),0 2px 8px rgba(15,23,42,.04);
}
.candidate-chat-header {
  min-height:82px;
  padding:20px 24px;
  border-bottom:1px solid #E2E8F0;
  display:flex;
  align-items:center;
  justify-content:space-between;
  background:linear-gradient(135deg,#FFFFFF 0%,#F8FAFC 100%);
}
.candidate-chat-person {
  display:flex;
  align-items:center;
  gap:12px;
}
.candidate-chat-avatar {
  width:48px;height:48px;border-radius:50%;
  background:linear-gradient(135deg,#2563EB,#1D4ED8);
  color:white;display:grid;place-items:center;
  font-size:14px;font-weight:850;
  box-shadow:0 10px 22px rgba(37,99,235,.24),inset 0 0 0 4px rgba(255,255,255,.12);
}
.candidate-chat-person strong { display:block;color:#0F172A;font-size:14px; }
.candidate-chat-person small { color:#16A34A;font-size:11px;font-weight:700; }
.candidate-chat-demo {
  color:#475569;border:1px solid #CBD5E1;border-radius:999px;
  padding:7px 12px;font-size:11px;font-weight:750;background:white;
}
.candidate-chat-body { padding:24px 22px 18px; }
.candidate-intro {
  color:#334155;font-size:16px;line-height:1.6;margin:0 0 14px;
}
.candidate-priya-row {
  display:flex;align-items:flex-end;gap:10px;margin:10px 0;
}
.candidate-priya-bubble {
  max-width:520px;background:#EFF6FF;border:1px solid #DBEAFE;
  border-radius:6px 14px 14px 14px;padding:12px 14px;
  color:#1E293B;font-size:14px;line-height:1.45;
}
.candidate-priya-bubble strong {
  display:block;color:#2563EB;font-size:9px;letter-spacing:.09em;margin-bottom:5px;
}
.candidate-priya-dot {
  width:36px;height:36px;flex:0 0 36px;border-radius:50%;
  background:#2563EB;color:white;display:grid;place-items:center;
  font-size:11px;font-weight:850;
}
.candidate-input-row { margin:18px 0 8px; }
.candidate-chat-body [data-testid="stTextInput"] input,
.candidate-chat-body [data-testid="stFileUploader"] section {
  min-height:52px;border-radius:12px !important;
  border-color:#CBD5E1 !important;
}
.candidate-chat-actions { padding:0 22px 22px; }
.candidate-chat-intro { color:#475569;font-size:14px;line-height:1.6;margin:0 0 18px; }
.chat-speaker { color:#2563EB;font-size:9px;font-weight:850;letter-spacing:.08em;margin-bottom:5px; }
[data-testid="stChatMessage"] {
  background:transparent;
  border:0;
  padding:8px 0;
  width:100%;
  align-items:flex-end;
}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) {
  flex-direction:row;
  justify-content:flex-start;
}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
  flex-direction:row-reverse;
  justify-content:flex-start;
}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) [data-testid="stChatMessageContent"] {
  max-width:78%;
  background:#EFF6FF;
  border:1px solid #DBEAFE;
  border-radius:6px 16px 16px 16px;
  padding:12px 14px;
  color:#1E293B;
  margin-right:auto;
}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"] {
  max-width:78%;
  background:#2563EB;
  border-radius:16px 16px 6px 16px;
  padding:12px 14px;
  color:#FFFFFF;
  margin-left:auto;
  text-align:left;
  box-shadow:0 8px 18px rgba(37,99,235,.12);
}
[data-testid="stChatMessageContent"] { font-size:14px; line-height:1.5; }
[data-testid="stChatInput"] textarea {
  border-radius:16px !important;
  border:1.5px solid #CBD5E1 !important;
  min-height:58px !important;
  background:#FFFFFF !important;
  box-shadow:0 8px 24px rgba(15,23,42,.06);
  padding:16px 58px 16px 16px !important;
  color:#0F172A !important;
}
[data-testid="stChatInput"] textarea:focus {
  border-color:#2563EB !important;
  box-shadow:0 0 0 3px rgba(37,99,235,.10),0 8px 24px rgba(15,23,42,.06) !important;
}
[data-testid="stChatInput"] { background:transparent;padding:10px 0 0; }
[data-testid="stVerticalBlockBorderWrapper"] {
  border-radius:26px !important;
  border:1px solid #D8E2F0 !important;
  box-shadow:0 28px 64px rgba(15,23,42,.12),0 4px 12px rgba(15,23,42,.04);
  overflow:hidden;
  background:#FFFFFF;
}
[data-testid="stChatMessageAvatarAssistant"] {
  width:38px!important;height:38px!important;
  border:2px solid #DBEAFE;
  box-shadow:0 8px 18px rgba(37,99,235,.12);
}
[data-testid="stChatMessageAvatarUser"] {
  width:38px!important;height:38px!important;
  border:2px solid #E2E8F0;
}
.setup-chat-row {
  display:flex;
  align-items:flex-end;
  gap:10px;
  width:100%;
  margin:12px 0;
}
.setup-chat-row.user {
  flex-direction:row-reverse;
}
.setup-chat-avatar {
  width:38px;
  height:38px;
  flex:0 0 38px;
  border-radius:50%;
  display:grid;
  place-items:center;
  font-size:12px;
  font-weight:850;
}
.setup-chat-row.assistant .setup-chat-avatar {
  background:#2563EB;
  color:white;
  border:2px solid #DBEAFE;
  box-shadow:0 8px 18px rgba(37,99,235,.12);
}
.setup-chat-row.user .setup-chat-avatar {
  background:#F1F5F9;
  color:#475569;
  border:2px solid #E2E8F0;
}
.setup-chat-bubble {
  max-width:78%;
  font-size:14px;
  line-height:1.5;
  padding:12px 14px;
}
.setup-chat-row.assistant .setup-chat-bubble {
  background:#EFF6FF;
  border:1px solid #DBEAFE;
  border-radius:6px 16px 16px 16px;
  color:#1E293B;
}
.setup-chat-row.user .setup-chat-bubble {
  background:#2563EB;
  border-radius:16px 16px 6px 16px;
  color:white;
  box-shadow:0 8px 18px rgba(37,99,235,.12);
}
.setup-chat-speaker {
  color:#2563EB;
  font-size:9px;
  font-weight:850;
  letter-spacing:.08em;
  margin-bottom:5px;
}
.candidate-chat-actions .stButton > button { min-height:52px;border-radius:12px; }
@keyframes priyaPulse { 0%,100% { opacity:.35; transform:translateY(0); } 50% { opacity:1; transform:translateY(-3px); } }
@media (max-width:640px) {
  .block-container { padding-left:16px !important; padding-right:16px !important; }
  .brand-tag { display:none; }
  .hero { padding:28px 22px; }
  .hero h1 { font-size:32px; }
  .progress-wrap { grid-template-columns:repeat(3,1fr); }
  .top-account { min-height:48px; }
}
</style>

<div class="intervai-nav">
  <div class="brand">
    <div class="brand-mark">IA</div>
    <div><div class="brand-name">Interv<span>AI</span></div></div>
    <div class="brand-tag">Interview Smarter. Perform Better.</div>
  </div>
</div>
""", unsafe_allow_html=True)

account_left, account_right = st.columns([4, 1], vertical_alignment="center")
with account_left:
    st.markdown('<div class="status-pill"><span class="status-dot"></span> AI practice studio</div>', unsafe_allow_html=True)
with account_right:
    if st.session_state.get("demo_mode"):
        if st.button("Exit demo", type="secondary"):
            st.session_state.demo_mode = False
            st.session_state.app_view = "landing"
            st.query_params["view"] = "landing"
            st.rerun()
    elif st.session_state.get("auth_user"):
        user = st.session_state.auth_user
        st.caption(f"Signed in as {user['name']}")
        if st.button("Sign out", type="secondary"):
            st.session_state.auth_user = None
            st.session_state.demo_mode = False
            st.session_state.app_view = "landing"
            st.query_params["view"] = "landing"
            st.rerun()




def init_state():
    defaults = {
        "candidate_name": "",
        "job_role": "",
        "resume_text": "",
        "resume_analysis": None,
        "questions": [],
        "answers": [],
        "question_index": 0,
        "mode": None,
        "started": False,
        "video_session": None,
        "final_result": None,
        "priya_typing_shown_index": -1,
        "candidate_chat_stage": "name",
        "candidate_chat_messages": [],
        "candidate_chat_pending_reply": None,
        "video_transcript_answers": [],
        "app_view": "dashboard",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def reset_state():
    preserved = {
        "app_view": st.session_state.get("app_view", "dashboard"),
        "auth_user": st.session_state.get("auth_user"),
        "demo_mode": st.session_state.get("demo_mode", False),
    }
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    init_state()
    for key, value in preserved.items():
        if value is not None:
            st.session_state[key] = value


init_state()

if st.session_state.resume_analysis:
    progress_index = 3
    if st.session_state.started:
        progress_index = 5
    if st.session_state.final_result:
        progress_index = 6

    labels = ["Details", "Resume", "Analysis", "Mode", "Interview", "Results"]
    progress_html = '<div class="progress-wrap">'
    for index, label in enumerate(labels, start=1):
        track = "done" if index < progress_index else ("active" if index == progress_index else "")
        label_class = "active-label" if index == progress_index else ""
        progress_html += f'<div class="progress-step {label_class}"><div class="progress-track {track}"></div>{index}. {label}</div>'
    progress_html += '</div>'
    st.markdown(progress_html, unsafe_allow_html=True)

if not st.session_state.resume_analysis:
    setup_stage = st.session_state.candidate_chat_stage
    if setup_stage == "role":
        next_prompt = f"Nice to meet you, {st.session_state.candidate_name}. Which role are you applying for?"
    elif setup_stage == "resume":
        next_prompt = "Please upload your text-based PDF resume."
    else:
        next_prompt = None

    if next_prompt and not any(
        message["role"] == "assistant" and message["content"] == next_prompt
        for message in st.session_state.candidate_chat_messages
    ):
        st.session_state.candidate_chat_pending_reply = next_prompt

    left_space, chat_col, right_space = st.columns([1, 8, 1], gap="small")
    with chat_col:
        with st.container(border=True):
            st.markdown("""
            <div class="candidate-chat-header">
              <div class="candidate-chat-person">
                <div class="candidate-chat-avatar">S</div>
                <div><strong>Sam · AI Interviewer</strong><small>● AVAILABLE NOW</small></div>
              </div>
              <div class="candidate-chat-demo">Guest setup</div>
            </div>
            """, unsafe_allow_html=True)
            st.markdown("""
            <div class="candidate-chat-intro">
              Let us prepare your interview. It takes about five minutes.
            </div>
            """, unsafe_allow_html=True)

            for message in st.session_state.candidate_chat_messages:
                role_name = message["role"]
                content = message["content"]
                if role_name == "assistant":
                    st.markdown(
                        f'<div class="setup-chat-row assistant">'
                        f'<div class="setup-chat-avatar">S</div>'
                        f'<div class="setup-chat-bubble"><div class="setup-chat-speaker">SAM · AI INTERVIEWER</div>{escape(str(content))}</div>'
                        f'</div>',
                        unsafe_allow_html=True,
                    )
                else:
                    st.markdown(
                        f'<div class="setup-chat-row user">'
                        f'<div class="setup-chat-avatar">U</div>'
                        f'<div class="setup-chat-bubble">{escape(str(content))}</div>'
                        f'</div>',
                        unsafe_allow_html=True,
                    )

            if st.session_state.candidate_chat_pending_reply:
                typing = st.empty()
                typing.markdown(
                    '<div class="setup-chat-row assistant">'
                    '<div class="setup-chat-avatar">S</div>'
                    '<div class="typing-bubble"><span>Sam is typing</span><i></i><i></i><i></i></div>'
                    '</div>',
                    unsafe_allow_html=True,
                )
                time.sleep(1.4)
                typing.empty()
                st.session_state.candidate_chat_messages.append({
                    "role": "assistant",
                    "content": st.session_state.candidate_chat_pending_reply,
                })
                st.session_state.candidate_chat_pending_reply = None
                st.rerun()

            if setup_stage == "name":
                st.markdown(
                    '<div class="setup-chat-row assistant"><div class="setup-chat-avatar">S</div>'
                    '<div class="setup-chat-bubble"><div class="setup-chat-speaker">SAM · AI INTERVIEWER</div>'
                    'Hi! What is your name?</div></div>',
                    unsafe_allow_html=True,
                )
                answer = st.chat_input("Type your name...", key="candidate_name_chat")
                if answer and answer.strip():
                    st.session_state.candidate_name = answer.strip()
                    st.session_state.candidate_chat_messages.append({"role": "assistant", "content": "Hi! What is your name?"})
                    st.session_state.candidate_chat_messages.append({"role": "user", "content": answer.strip()})
                    st.session_state.candidate_chat_stage = "role"
                    st.session_state.candidate_chat_pending_reply = (
                        f"Nice to meet you, {answer.strip()}. Which role are you applying for?"
                    )
                    st.rerun()

            elif setup_stage == "role":
                answer = st.chat_input("Type the role, for example AI Engineer...", key="candidate_role_chat")
                if answer and answer.strip():
                    st.session_state.job_role = answer.strip()
                    st.session_state.candidate_chat_messages.append({"role": "user", "content": answer.strip()})
                    st.session_state.candidate_chat_stage = "resume"
                    st.session_state.candidate_chat_pending_reply = "Please upload your text-based PDF resume."
                    st.rerun()

            else:
                pdf = st.file_uploader("Upload resume PDF", type=["pdf"], key="candidate_resume_chat")
                st.caption("PDF format • Maximum 5 MB • Text-based PDFs")
                if st.button("Start resume analysis", type="primary", use_container_width=True):
                    if pdf is None:
                        st.error("Please upload your PDF resume.")
                    else:
                        try:
                            with st.spinner("Reading and analyzing your resume..."):
                                text = extract_resume_text(pdf)
                                analysis = analyze_resume(text, st.session_state.job_role)

                            st.session_state.resume_text = text
                            st.session_state.resume_analysis = analysis
                            st.session_state.questions = []
                            st.session_state.answers = []
                            st.session_state.question_index = 0
                            st.session_state.final_result = None
                            st.success("Resume analysis completed.")
                            st.rerun()
                        except Exception as exc:
                            st.error(str(exc))

if st.session_state.resume_analysis:
    st.markdown('<div class="section-kicker">Step 03</div><div class="section-title">Your resume, decoded</div>', unsafe_allow_html=True)
    analysis = st.session_state.resume_analysis
    st.markdown(
        f'<div class="analysis-summary"><strong>AI profile summary</strong><br>{analysis.get("summary", "No summary returned.")}</div>',
        unsafe_allow_html=True,
    )

    category_items = [
        ("Education", "education"),
        ("Skills", "skills"),
        ("Experience", "experience"),
        ("Projects", "projects"),
        ("Certifications", "certifications"),
        ("Role strengths", "role_strengths"),
        ("Skill gaps", "skill_gaps"),
        ("Interview topics", "interview_topics"),
    ]
    col_left, col_right = st.columns(2, gap="large")
    for position, (title, key) in enumerate(category_items):
        target = col_left if position % 2 == 0 else col_right
        with target:
            with st.expander(title, expanded=position < 2):
                values = analysis.get(key, [])
                if values:
                    for value in values:
                        st.write(f"• {value}")
                else:
                    st.write("Not specified in resume.")

    st.markdown('<div class="section-kicker" style="margin-top:26px">Step 04</div><div class="section-title">Choose your interview format</div>', unsafe_allow_html=True)
    mode = st.radio("Select interview mode", ["Text Interview", "Video Interview"], horizontal=True)

    mode_left, mode_right = st.columns(2, gap="large")
    with mode_left:
        st.markdown('<div class="mode-card"><strong>Text Interview</strong><br><small>Answer questions at your own pace in a focused writing experience.</small></div>', unsafe_allow_html=True)
    with mode_right:
        st.markdown('<div class="mode-card"><strong>Video Interview</strong><br><small>Practice with a live Beyond Presence virtual interviewer.</small></div>', unsafe_allow_html=True)

    if st.button("Start interview", type="primary"):
        try:
            with st.spinner("Preparing interview questions..."):
                questions = generate_questions(
                    st.session_state.candidate_name,
                    st.session_state.job_role,
                    st.session_state.resume_analysis,
                    count=5,
                )

            st.session_state.questions = questions
            st.session_state.answers = []
            st.session_state.question_index = 0
            st.session_state.mode = mode
            st.session_state.final_result = None

            if mode == "Video Interview":
                st.session_state.video_session = create_video_interview_session(
                    st.session_state.candidate_name,
                    st.session_state.job_role,
                    st.session_state.questions,
                )

            st.session_state.started = True
            st.rerun()
        except BeyondPresenceNotConfiguredError as exc:
            st.warning(str(exc))
            st.info("Configure Beyond Presence or select Text Interview.")
        except NotImplementedError as exc:
            st.warning(str(exc))
            st.info("Complete the official Beyond Presence integration first.")
        except Exception as exc:
            st.error(f"Could not start interview: {exc}")

if st.session_state.started:
    st.markdown('<div class="section-kicker">Step 05</div><div class="section-title">Live interview</div>', unsafe_allow_html=True)

    if st.session_state.mode == "Video Interview":
        video_session = st.session_state.video_session
        iframe_url = video_session["iframe_url"]
        agent_id = video_session["agent_id"]

        st.info(
            "Allow camera and microphone access in your browser. "
            "Speak your answers into the microphone; the avatar will not use typed chat answers."
        )
        st.link_button("Open video interview in a full browser tab", iframe_url)
        st.components.v1.html(
            f'<iframe src="{iframe_url}" allow="camera; microphone; fullscreen" '
            'allowfullscreen style="border:0;width:100%;height:650px;border-radius:16px;"></iframe>',
            height=660,
        )

        col_refresh, col_finish = st.columns(2)
        with col_refresh:
            if st.button("Refresh video answers"):
                try:
                    answers = get_latest_user_answers(agent_id)
                    st.session_state.video_transcript_answers = answers
                    st.success(f"Captured {len(answers)} candidate answer(s).")
                except Exception as exc:
                    st.error(str(exc))

        with col_finish:
            if st.button("Finish and evaluate video interview", type="primary"):
                try:
                    answers = get_latest_user_answers(agent_id)
                    st.session_state.video_transcript_answers = answers
                    questions = st.session_state.questions

                    if len(answers) < len(questions):
                        st.warning(
                            f"Only {len(answers)} answer transcript(s) are available. "
                            f"The interview needs {len(questions)} answers. Refresh after the call finishes."
                        )
                    else:
                        st.session_state.answers = []
                        for question, candidate_answer in zip(questions, answers):
                            record = create_answer_record(question, candidate_answer)
                            evaluation = evaluate_answer(
                                st.session_state.job_role,
                                record["question"],
                                record["answer"],
                                st.session_state.resume_analysis,
                            )
                            record.update(evaluation)
                            st.session_state.answers.append(record)

                        st.session_state.final_result = calculate_final_score(st.session_state.answers)
                        st.rerun()
                except Exception as exc:
                    st.error(str(exc))
    else:
        questions = st.session_state.questions
        index = st.session_state.question_index

        if index < len(questions):
            question = questions[index]
            difficulty = question.get("difficulty", "Medium")
            topic = question.get("topic", "General")

            avatar_url = "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=160&q=85"
            if st.session_state.priya_typing_shown_index != index:
                typing = st.empty()
                typing.markdown(
                    f'<div class="priya-row">'
                    f'<img class="priya-avatar" src="{avatar_url}" alt="Sam, AI interviewer">'
                    f'<div><div class="priya-meta">Sam <span style="color:#94A3B8;font-weight:600">· AI Interviewer</span></div>'
                    f'<div class="typing-bubble"><span>Sam is typing</span><i></i><i></i><i></i></div></div></div>',
                    unsafe_allow_html=True,
                )
                time.sleep(1.5)
                typing.empty()
                st.session_state.priya_typing_shown_index = index

            st.markdown(
                f'<div class="priya-row">'
                f'<img class="priya-avatar" src="{avatar_url}" alt="Sam, AI interviewer">'
                f'<div><div class="priya-meta">Sam <span style="color:#94A3B8;font-weight:600">· AI Interviewer</span></div>'
                f'<div class="question-card"><div class="question-number">Question {index + 1} of {len(questions)} · {escape(str(topic))}</div>'
                f'<div class="question-text">{escape(str(question["question"]))}</div>'
                f'<small>Difficulty: {escape(str(difficulty))}</small></div></div></div>',
                unsafe_allow_html=True,
            )
            answer = st.text_area("Your answer", key=f"answer_{index}", height=150, placeholder="Speak through your answer clearly and include a practical example…")

            if st.button("Submit answer", key=f"submit_{index}", type="primary"):
                try:
                    record = create_answer_record(question, answer)
                    with st.spinner("Evaluating your answer..."):
                        evaluation = evaluate_answer(
                            st.session_state.job_role,
                            record["question"],
                            record["answer"],
                            st.session_state.resume_analysis,
                        )
                    record.update(evaluation)
                    st.session_state.answers.append(record)
                    st.session_state.question_index += 1
                    st.rerun()
                except Exception as exc:
                    st.error(str(exc))
        else:
            st.success("You have completed all interview questions.")

    if (
        st.session_state.mode == "Text Interview"
        and st.session_state.questions
        and len(st.session_state.answers) == len(st.session_state.questions)
        and st.session_state.final_result is None
    ):
        st.session_state.final_result = calculate_final_score(st.session_state.answers)

if st.session_state.final_result:
    result = st.session_state.final_result
    st.markdown('<div class="section-kicker">Step 06</div><div class="section-title">Your interview results</div>', unsafe_allow_html=True)
    st.markdown(
        f'<div class="result-banner"><strong>Excellent work — you completed the interview.</strong><br>'
        f'<span style="color:#A1A1AA">Review the feedback below and turn each insight into your next step.</span></div>',
        unsafe_allow_html=True,
    )

    metric_left, metric_right = st.columns([1, 2], gap="large")
    with metric_left:
        st.metric("Overall score", f"{result['overall_score']}/100")
    with metric_right:
        st.write(result["summary"])

    col1, col2 = st.columns(2, gap="large")
    with col1:
        st.markdown('<div class="section-kicker">Keep doing</div><div class="section-title">Strengths</div>', unsafe_allow_html=True)
        for item in result["strengths"]:
            st.markdown(f'<div class="mode-card"><strong style="color:#16A34A">Strength</strong><br>{escape(str(item))}</div>', unsafe_allow_html=True)
            st.write("")
    with col2:
        st.markdown('<div class="section-kicker">Next level</div><div class="section-title">Areas to improve</div>', unsafe_allow_html=True)
        for item in result["improvements"]:
            st.markdown(f'<div class="mode-card"><strong style="color:#2563EB">Focus area</strong><br>{escape(str(item))}</div>', unsafe_allow_html=True)
            st.write("")

    st.markdown('<div class="section-kicker" style="margin-top:24px">Feedback review</div><div class="section-title">Answer-by-answer</div>', unsafe_allow_html=True)
    for number, record in enumerate(st.session_state.answers, start=1):
        with st.expander(f"Question {number}: {record['question']}"):
            st.write("**Your answer:**", record["answer"])
            st.write("**Score:**", f"{record['score']}/10")
            st.write("**Feedback:**", record.get("feedback", ""))

    if st.button("Start a new interview"):
        reset_state()
        st.rerun()

st.markdown('<div class="footer">IntervAI • AI practice feedback is approximate and is not a hiring decision.</div>', unsafe_allow_html=True)
