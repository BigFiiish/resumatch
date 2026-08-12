from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from . import analyzer, llm
from .schemas import AnalyzeRequest, AnalyzeResponse

load_dotenv()

app = FastAPI(
    title="ResuMatch API",
    description="Scores a resume against a job description and explains the gaps.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
async def health() -> dict:
    return {"status": "ok", "engine": "llm" if llm.is_configured() else "local"}


@app.post("/api/analyze", response_model=AnalyzeResponse)
async def analyze_endpoint(request: AnalyzeRequest) -> AnalyzeResponse:
    result = analyzer.analyze(request.resume, request.job_description)
    if llm.is_configured():
        result = await llm.enhance(request.resume, request.job_description, result)
    return AnalyzeResponse(**result)
