from pydantic import BaseModel, Field


class CandidateDetails(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    job_role: str = Field(min_length=1, max_length=160)


class ResumeAnalysis(BaseModel):
    summary: str
    education: list[str] = []
    skills: list[str] = []
    experience: list[str] = []
    projects: list[str] = []
    certifications: list[str] = []
    role_strengths: list[str] = []
    skill_gaps: list[str] = []
    interview_topics: list[str] = []


class AnswerEvaluation(BaseModel):
    score: float = Field(ge=0, le=10)
    correctness: str
    strengths: list[str] = []
    improvements: list[str] = []
    feedback: str


class FinalEvaluation(BaseModel):
    overall_score: float = Field(ge=0, le=100)
    strengths: list[str] = []
    improvements: list[str] = []
    summary: str
