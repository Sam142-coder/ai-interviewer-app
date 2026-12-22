from pathlib import Path

import streamlit as st


@st.cache_resource
def _read_landing_css() -> str:
    css_path = Path(__file__).parent / "styles" / "landing.css"
    return css_path.read_text(encoding="utf-8")


SVG_CHAT = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M21 15a3 3 0 0 1-3 3H8l-5 3V7a3 3 0 0 1 3-3h12a3 3 0 0 1 3 3z"/><path d="M8 10h8M8 14h5"/></svg>'
SVG_TARGET = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/></svg>'
SVG_MIC = '''<svg width="22" height="22" viewBox="0 0 24 24" fill="none" aria-hidden="true">
  <rect x="3" y="3" width="18" height="18" rx="6" fill="#2563EB"/>
  <path d="M7.5 12.5v-2M10.5 15V9M13.5 16.5V7.5M16.5 14v-4" stroke="#FFFFFF" stroke-width="1.8" stroke-linecap="round"/>
  <circle cx="18" cy="6" r="2.2" fill="#60A5FA" stroke="#FFFFFF" stroke-width="1"/>
</svg>'''
SVG_USER = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg>'
SVG_UPLOAD = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 16V4M7 9l5-5 5 5M5 20h14"/></svg>'
SVG_CHART = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg>'


def render_landing_page() -> None:
    css = _read_landing_css()

    st.set_page_config(page_title="IntervAI", page_icon="I", layout="wide")
    st.html(f"<style>{css}</style>")

    html = f"""
<div class="intervai-landing" id="landing-home">
  <header class="landing-header">
    <div class="landing-header-inner">
      <a class="brand" href="#landing-home" aria-label="IntervAI home">
        <span class="brand-name">Interv<span>AI</span></span>
      </a>
      <nav class="nav-links" aria-label="Main navigation">
        <a href="#landing-home">Home</a>
        <a href="#features">Features</a>
        <a href="#how-it-works">How It Works</a>
        <a href="#interview-modes">Interview Modes</a>
        <a href="#about">About</a>
      </nav>
      <div class="header-actions">
        <a class="sign-in-link" href="?view=login">Sign in</a>
        <a class="demo-link" href="?view=demo">Try Demo</a>
        <a class="dashboard-link" href="?view=dashboard">Dashboard →</a>
      </div>
    </div>
  </header>

  <main>
    <section class="hero-section">
      <div class="landing-container hero-grid">
        <div>
          <div class="eyebrow">AI-POWERED MOCK INTERVIEW PLATFORM</div>
          <h1>Your Next Interview.<br><span>Your Best Performance.</span></h1>
          <p class="hero-copy">Turn your resume into an interview advantage. Practice with an AI interviewer, discover your strengths, identify missing skills, and get personalized feedback to prepare for your dream job.</p>
          <a class="primary-cta" href="?view=dashboard">Start Your Interview →</a>
          <a class="secondary-cta" href="#features">Explore Features</a>
          <a class="secondary-cta" href="?view=demo">Try Demo</a>
          <div class="trust-row">
            <span class="trust-item"><span class="trust-check">✓</span>Resume-Based Questions</span>
            <span class="trust-item"><span class="trust-check">✓</span>5-Minute Mock Interviews</span>
            <span class="trust-item"><span class="trust-check">✓</span>Instant AI Feedback</span>
          </div>
        </div>

        <div class="preview-shell" aria-label="Illustrative IntervAI dashboard preview">
          <div class="preview-window">
            <div class="preview-bar"><div class="preview-dots"><i></i><i></i><i></i></div><span class="preview-label">Illustrative preview</span></div>
            <div class="preview-body">
              <aside class="preview-sidebar">
                <div class="mini-profile"><div class="mini-avatar">CA</div><div><strong>Candidate</strong><small>Target role</small></div></div>
                <div class="mini-nav"><span class="active">Overview</span><span>Resume analysis</span><span>Interview</span><span>Scorecard</span></div>
              </aside>
              <div class="preview-main">
                <div class="preview-heading"><strong>Interview preparation</strong><span>In progress</span></div>
                <div class="preview-grid">
                  <div>
                    <div class="preview-card">
                      <span class="label">AI-GENERATED QUESTION</span>
                      <div class="preview-question">How would you describe your most relevant project experience?</div>
                      <div class="answer-lines"><i></i><i></i><i></i></div>
                    </div>
                    <div class="preview-card" style="margin-top:10px">
                      <span class="label">RESUME ANALYSIS</span>
                      <div class="resume-status"><span>Skills identified <i></i></span><span>Experience mapped <i></i></span><span>Role strengths <i></i></span></div>
                    </div>
                  </div>
                  <div class="preview-card">
                    <span class="label">SAMPLE SCORECARD</span>
                    <div class="score-ring"><span>78<small>/100</small></span></div>
                    <div class="resume-status"><span>Overall preview <i></i></span></div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="value-strip">
      <div class="value-grid">
        <div class="value-item">Resume Intelligence</div>
        <div class="value-item">AI-Powered Questions</div>
        <div class="value-item">Text &amp; Video Interviews</div>
        <div class="value-item">Personalized Assessment</div>
      </div>
    </section>

    <section class="section" id="about">
      <div class="landing-container">
        <div class="section-head"><h2>Interviews Shouldn't Be a Guessing Game.</h2><p>Preparing for an interview is more than memorizing answers. You need to understand your strengths, communicate your knowledge, and know where you need to improve.</p></div>
        <div class="problem-grid">
          <article class="problem-card"><h3>Unprepared Interviews</h3><p>Practising without knowing whether your answers are relevant or complete.</p></article>
          <article class="problem-card"><h3>Resume Gaps</h3><p>Not knowing which skills your resume is missing for your target role.</p></article>
          <article class="problem-card"><h3>No Personal Feedback</h3><p>Preparing without meaningful feedback on your interview performance.</p></article>
        </div>
        <div class="solution-note">IntervAI brings resume analysis, realistic mock interviews and actionable AI feedback together in one platform.</div>
      </div>
    </section>

    <section class="section alt" id="features">
      <div class="landing-container">
        <div class="section-head"><h2>Everything You Need to Prepare with Confidence.</h2><p>From your resume to your final scorecard, IntervAI helps you understand and improve your interview readiness.</p></div>
        <div class="feature-grid">
          <article class="feature-card"><h3>Resume Intelligence</h3><p>Upload your PDF resume and let AI identify your education, skills, experience and projects.</p></article>
          <article class="feature-card"><h3>Personalized Questions</h3><p>Get interview questions generated around your resume and the job role you're targeting.</p></article>
          <article class="feature-card"><h3>AI Video Interview</h3><p>Practise with a virtual AI interviewer powered by Beyond Presence.</p></article>
          <article class="feature-card"><h3>Text-Based Interview</h3><p>Take a structured chatbot interview and answer questions at your own pace.</p></article>
          <article class="feature-card"><h3>Answer-Wise Evaluation</h3><p>Understand how you performed with individual answer scores and constructive feedback.</p></article>
          <article class="feature-card"><h3>Personalized Growth Plan</h3><p>Discover missing skills and receive one project recommendation to strengthen your profile.</p></article>
        </div>
      </div>
    </section>

    <section class="section" id="how-it-works">
      <div class="landing-container">
        <div class="section-head"><h2>Your Interview Journey in 5 Simple Steps.</h2></div>
        <div class="steps">
          <article class="step"><div class="step-icon" aria-label="Step 1"><span>01</span></div><div><div class="step-number">STEP 01</div><h3>Enter Your Details</h3><p>Tell us your name and the job role you are preparing for.</p></div></article>
          <article class="step"><div class="step-icon" aria-label="Step 2"><span>02</span></div><div><div class="step-number">STEP 02</div><h3>Upload Your Resume</h3><p>Upload your PDF resume to begin personalized AI analysis.</p></div></article>
          <article class="step"><div class="step-icon" aria-label="Step 3"><span>03</span></div><div><div class="step-number">STEP 03</div><h3>Choose Your Interview</h3><p>Select text or a virtual AI video interview.</p></div></article>
          <article class="step"><div class="step-icon" aria-label="Step 4"><span>04</span></div><div><div class="step-number">STEP 04</div><h3>Complete Your Interview</h3><p>Answer role-specific and resume-based questions.</p></div></article>
          <article class="step"><div class="step-icon" aria-label="Step 5"><span>05</span></div><div><div class="step-number">STEP 05</div><h3>Get Your Scorecard</h3><p>Review your score, feedback, missing skills and next project.</p></div></article>
        </div>
      </div>
    </section>

    <section class="section alt" id="interview-modes">
      <div class="landing-container">
        <div class="section-head"><h2>Choose How You Want to Practice.</h2><p>Two ways to practise. One goal: becoming interview-ready.</p></div>
        <div class="mode-grid">
          <article class="mode-card">
            <div><div class="eyebrow">VIDEO MODE</div><h3>AI Video Interview</h3><p>Experience a realistic interview with an AI-powered virtual interviewer.</p><ul class="mode-features"><li>✓ Beyond Presence virtual interviewer</li><li>✓ Interactive video experience</li><li>✓ Resume-based questions</li><li>✓ AI-powered answer evaluation</li></ul><a class="text-link" href="?view=dashboard">Explore Video Interview →</a></div>
          </article>
          <article class="mode-card">
            <div><div class="eyebrow">TEXT MODE</div><h3>AI Text Interview</h3><p>Practise through a structured AI-powered text conversation.</p><ul class="mode-features"><li>✓ Interactive chatbot</li><li>✓ Personalized questions</li><li>✓ Typed answers</li><li>✓ Individual feedback and scoring</li></ul><a class="text-link" href="?view=dashboard">Explore Text Interview →</a></div>
          </article>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="landing-container">
        <div class="section-head"><h2>More Than Just a Score. A Clear Path to Improvement.</h2><p>Every interview ends with actionable insights to help you understand your performance and prepare smarter.</p></div>
        <div class="score-layout">
          <div class="scorecard">
            <div class="score-header"><strong>Performance overview</strong><span class="sample-tag">Sample preview</span></div>
            <div class="score-content"><div class="big-ring"><span>74<small>/ 100</small></span></div><div>
              <div class="answer-row"><div><strong>How would you explain your project?</strong><small>Clear structure and relevant example</small></div><span class="answer-score">8/10</span></div>
              <div class="answer-row"><div><strong>How do you solve technical problems?</strong><small>Good reasoning; add more detail</small></div><span class="answer-score">7/10</span></div>
            </div></div>
          </div>
          <div class="insight-grid">
            <div class="insight-box"><strong>Strengths identified</strong><ul><li>Clear communication</li><li>Project relevance</li></ul></div>
            <div class="insight-box"><strong>Skills to improve</strong><ul><li>Technical depth</li><li>Problem explanation</li></ul></div>
            <div class="insight-box"><strong>Missing resume skills</strong><ul><li>Cloud fundamentals</li><li>System design</li></ul></div>
            <div class="insight-box project-box"><strong>Recommended next project</strong><span style="color:#64748B;font-size:12px">Build a cloud-deployed portfolio application that demonstrates data, APIs and deployment.</span></div>
          </div>
        </div>
      </div>
    </section>

    <section class="cta-section">
      <div class="cta-box">
        <div><h2>Your Next Opportunity Starts with Preparation.</h2><p>Take a five-minute mock interview, discover where you stand, and build a stronger path towards your career goals.</p></div>
        <div><a class="primary-cta large" href="?view=dashboard">Start Your Free Mock Interview →</a><div style="color:#94A3B8;font-size:12px;margin-top:10px">Resume-based questions. AI-powered feedback.</div></div>
      </div>
    </section>
  </main>

  <footer class="footer">
    <div class="footer-main">
      <div class="footer-brand"><a class="brand" href="#landing-home"><span class="brand-name">Interv<span>AI</span></span></a><p>Interview Smarter. Perform Better.<br>AI-powered interview preparation and candidate assessment platform.</p></div>
      <div class="footer-col"><h4>Product</h4><a href="#features">Features</a><a href="#how-it-works">How It Works</a><a href="#interview-modes">Interview Modes</a></div>
      <div class="footer-col"><h4>Platform</h4><a href="?view=dashboard">Go to Dashboard</a></div>
      <div class="footer-col"><h4>Project</h4><a href="#about">About IntervAI</a></div>
    </div>
    <div class="footer-bottom">© 2026 IntervAI. Built as an AI Interview Preparation Project.</div>
  </footer>
</div>
"""

    st.html(html)
