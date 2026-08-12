from pydantic import BaseModel, Field


class AnalyzeRequest(BaseModel):
    resume: str = Field(..., min_length=1, description="Plain-text resume content")
    job_description: str = Field(..., min_length=1, description="Plain-text job description")


class SkillMatch(BaseModel):
    skill: str
    in_resume: bool


class AnalyzeResponse(BaseModel):
    score: int = Field(..., ge=0, le=100, description="Overall match score")
    similarity: float = Field(..., ge=0.0, le=1.0, description="TF-IDF cosine similarity of the two documents")
    matched_skills: list[str]
    missing_skills: list[str]
    extra_skills: list[str] = Field(..., description="Skills on the resume the JD does not ask for")
    suggestions: list[str]
    summary: str
    engine: str = Field(..., description="'llm' when an AI provider was used, 'local' for the built-in analyzer")
