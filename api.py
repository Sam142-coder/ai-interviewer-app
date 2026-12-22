from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from services.groq_service import analyze_resume, generate_questions

app = FastAPI(title="AI Interviewer API", version="1.0.0")


class ResumeRequest(BaseModel):
    resume_text: str = Field(min_length=1, max_length=18000)
    job_role: str = Field(min_length=1, max_length=160)


class QuestionsRequest(BaseModel):
    candidate_name: str
    job_role: str
    resume_analysis: dict
    count: int = Field(default=5, ge=1, le=15)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/resume/analyze")
def resume_analyze(request: ResumeRequest):
    try:
        return analyze_resume(request.resume_text, request.job_role)
    except Exception as exc:
        raise HTTPException(status_code=502, detail="Resume analysis failed.") from exc


@app.post("/interview/questions")
def questions(request: QuestionsRequest):
    try:
        return {
            "questions": generate_questions(
                request.candidate_name,
                request.job_role,
                request.resume_analysis,
                request.count,
            )
        }
    except Exception as exc:
        raise HTTPException(status_code=502, detail="Question generation failed.") from exc
