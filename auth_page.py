from pathlib import Path

import streamlit as st

from utils.auth_store import authenticate, create_account


@st.cache_resource
def _read_auth_css() -> str:
    css_path = Path(__file__).parent / "styles" / "landing.css"
    return css_path.read_text(encoding="utf-8")


def _set_page_config() -> None:
    st.set_page_config(page_title="IntervAI Account", page_icon="I", layout="wide")


def _render_auth_css() -> None:
    st.html(f"<style>{_read_auth_css()}</style>")
    st.html("""
    <style>
      [data-testid="stHeader"] { display: none; }
      [data-testid="stAppViewContainer"] { background: #F8FAFC; }
      .block-container { max-width: 1600px !important; width: 100% !important; padding: 20px clamp(16px, 1.5vw, 24px) 32px !important; }
      .st-key-auth-shell { width: 100%; max-width: 1600px; margin: 0 auto; background: white; border: 1px solid #E2E8F0; border-radius: 20px; overflow: hidden; box-shadow: 0 22px 60px rgba(15,23,42,.08); }
      .st-key-auth-shell [data-testid="stHorizontalBlock"] { gap: 0; }
      .st-key-auth-shell [data-testid="stColumn"] { padding: 0; }
      .auth-brand-panel { min-height: 700px; height: 100%; box-sizing: border-box; background: linear-gradient(145deg,#0F172A 0%,#172554 68%,#2563EB 140%); color:white; padding:60px; display:flex; flex-direction:column; justify-content:space-between; }
      .auth-wordmark { color:white; font-size:28px; font-weight:850; letter-spacing:-1px; }
      .auth-wordmark span { color:#60A5FA; }
      .auth-brand-panel h1 { color:white; font-size:clamp(42px, 4vw, 52px); line-height:1.1; letter-spacing:-2px; margin:64px 0 18px; max-width:480px; }
      .auth-brand-panel p { color:#CBD5E1; max-width:480px; font-size:18px; line-height:1.7; }
      .auth-proof { display:flex; gap:12px; flex-wrap:wrap; }
      .auth-proof span { border:1px solid rgba(255,255,255,.16); background:rgba(255,255,255,.07); border-radius:999px; padding:9px 13px; font-size:14px; }
      .st-key-auth-form-panel { box-sizing: border-box; width: 100%; max-width: 680px; min-height: 700px; margin: 0 auto; padding: 56px clamp(36px, 5vw, 76px) 104px; }
      .st-key-auth-form-panel h2 { color:#0F172A; font-size:clamp(30px, 2.8vw, 38px); letter-spacing:-1.3px; }
      .st-key-auth-form-panel .auth-subtitle { color:#64748B; font-size:16px; margin:0 0 28px; }
      .st-key-auth-form-panel [data-testid="stWidgetLabel"] { font-size:15px; }
      .st-key-auth-form-panel input { font-size:16px; }
      .st-key-auth-form-panel [data-testid="stMarkdownContainer"] { font-size:15px; }
      .auth-back { color:#64748B; text-decoration:none; font-size:14px; }
      .auth-back:hover { color:#2563EB; }
      .auth-demo-link { color:#2563EB; text-decoration:none; font-weight:750; }
      @media(max-height:700px) and (min-width:641px) {
        .auth-brand-panel, .st-key-auth-form-panel { min-height:600px; }
        .auth-brand-panel { padding:44px; }
        .st-key-auth-form-panel { padding:36px clamp(36px, 5vw, 76px) 88px; }
      }
      @media(max-height:620px) and (min-width:641px) {
        .auth-brand-panel, .st-key-auth-form-panel { min-height:520px; }
        .auth-brand-panel { padding:32px; }
        .auth-brand-panel h1 { margin:40px 0 14px; }
        .st-key-auth-form-panel { padding:24px clamp(30px, 4vw, 60px) 64px; }
      }
      @media(max-width:640px) {
        .block-container { padding: 16px 16px 24px !important; }
        .st-key-auth-shell [data-testid="stHorizontalBlock"] { flex-direction: column; }
        .st-key-auth-shell [data-testid="stColumn"] { width: 100% !important; flex: 1 1 100%; }
        .auth-brand-panel { height: auto; min-height: 260px; padding: 28px; }
        .auth-brand-panel h1 { margin: 24px 0 10px; font-size: 32px; }
        .st-key-auth-form-panel { min-height: auto; padding: 28px 24px 64px; }
      }
    </style>
    """)


def render_login_page() -> None:
    _set_page_config()
    _render_auth_css()

    with st.container(key="auth-shell"):
        brand_column, form_column = st.columns(2, gap=None, vertical_alignment="center")
        with brand_column:
            st.html("""
            <div class="auth-brand-panel">
              <div class="auth-wordmark">Interv<span>AI</span></div>
              <div><h1>Walk into every interview prepared.</h1><p>Practice your resume-based answers, receive constructive feedback and build interview confidence.</p></div>
              <div class="auth-proof"><span>Resume analysis</span><span>Text & video</span><span>Instant feedback</span></div>
            </div>
            """)

        with form_column:
            with st.container(key="auth-form-panel"):
                st.html("""
        <a class="auth-back" href="./?view=landing">← Back to IntervAI</a>
        <h2 style="margin:24px 0 8px">Welcome back</h2>
        <p class="auth-subtitle">Sign in to continue to your interview dashboard.</p>
                """)

                with st.form("login_form", clear_on_submit=False):
                    email = st.text_input("Email address", placeholder="you@example.com")
                    password = st.text_input("Password", type="password", placeholder="Enter your password")
                    submitted = st.form_submit_button("Sign in", type="primary", width="stretch")

                if submitted:
                    success, user, message = authenticate(email, password)
                    if success:
                        st.session_state.auth_user = user
                        st.session_state.demo_mode = False
                        st.session_state.app_view = "dashboard"
                        st.query_params["view"] = "dashboard"
                        st.success(message)
                        st.rerun()
                    else:
                        st.error(message)

                st.markdown("<div style='margin-top:14px'>New to IntervAI? <a class='auth-demo-link' href='./?view=signup'>Create an account</a></div>", unsafe_allow_html=True)
                st.markdown("<div style='margin-top:12px'>Want to explore first? <a class='auth-demo-link' href='./?view=demo'>Try Demo</a></div>", unsafe_allow_html=True)


def render_signup_page() -> None:
    _set_page_config()
    _render_auth_css()

    with st.container(key="auth-shell"):
        brand_column, form_column = st.columns(2, gap=None, vertical_alignment="center")
        with brand_column:
            st.html("""
            <div class="auth-brand-panel">
              <div class="auth-wordmark">Interv<span>AI</span></div>
              <div><h1>Create your interview advantage.</h1><p>Start with your resume and receive focused, personalised practice for your target role.</p></div>
              <div class="auth-proof"><span>Free practice</span><span>Secure account</span><span>Clear insights</span></div>
            </div>
            """)

        with form_column:
            with st.container(key="auth-form-panel"):
                st.html("""
        <a class="auth-back" href="./?view=landing">← Back to IntervAI</a>
        <h2 style="margin:24px 0 8px">Create your account</h2>
        <p class="auth-subtitle">Set up IntervAI in less than a minute.</p>
                """)

                with st.form("signup_form", clear_on_submit=False):
                    name = st.text_input("Full name", placeholder="Your name")
                    email = st.text_input("Email address", placeholder="you@example.com")
                    password = st.text_input("Password", type="password", placeholder="At least 8 characters")
                    terms = st.checkbox("I understand that IntervAI provides practice feedback, not hiring decisions.")
                    submitted = st.form_submit_button("Create account", type="primary", width="stretch")

                if submitted:
                    if not terms:
                        st.error("Please confirm the feedback and practice notice.")
                    else:
                        success, message = create_account(name, email, password)
                        if success:
                            auth_success, user, login_message = authenticate(email, password)
                            if auth_success:
                                st.session_state.auth_user = user
                                st.session_state.demo_mode = False
                                st.session_state.app_view = "dashboard"
                                st.query_params["view"] = "dashboard"
                                st.success(message)
                                st.rerun()
                        else:
                            st.error(message)

                st.markdown("<div style='margin-top:14px'>Already have an account? <a class='auth-demo-link' href='./?view=login'>Sign in</a></div>", unsafe_allow_html=True)
                st.markdown("<div style='margin-top:12px'><a class='auth-demo-link' href='./?view=demo'>Try the demo instead</a></div>", unsafe_allow_html=True)
