from app.analyzer import analyze, extract_skills

RESUME = """
Full-stack developer with 2 years of experience building web apps with
React, TypeScript and Node.js. Built REST APIs with FastAPI and PostgreSQL,
deployed with Docker on AWS. Comfortable with Git and unit testing (pytest).
"""

JD = """
We are hiring a full-stack engineer. Requirements: strong React and
TypeScript, Python (FastAPI or Django), PostgreSQL, Docker, Kubernetes,
and experience with CI/CD. Nice to have: LangChain or RAG experience.
"""


def test_extract_skills_finds_expected_skills():
    skills = extract_skills(RESUME)
    assert {"React", "TypeScript", "Node.js", "FastAPI", "PostgreSQL", "Docker", "AWS"} <= skills


def test_extract_skills_respects_word_boundaries():
    # "go" must not match inside "google", "r" must not match inside "react"
    skills = extract_skills("I searched google for react tutorials")
    assert "Go" not in skills
    assert "R" not in skills
    assert "React" in skills


def test_analyze_reports_matched_and_missing():
    result = analyze(RESUME, JD)
    assert "React" in result["matched_skills"]
    assert "Kubernetes" in result["missing_skills"]
    assert "LangChain" in result["missing_skills"]
    assert "AWS" in result["extra_skills"]


def test_analyze_score_bounds_and_direction():
    good = analyze(RESUME, JD)["score"]
    bad = analyze("I am a pastry chef who decorates cakes.", JD)["score"]
    assert 0 <= bad < good <= 100


def test_analyze_handles_jd_without_recognizable_skills():
    result = analyze(RESUME, "Looking for someone friendly and motivated.")
    assert result["matched_skills"] == []
    assert 0 <= result["score"] <= 100
    assert result["engine"] == "local"


def test_identical_documents_have_high_similarity():
    result = analyze(RESUME, RESUME)
    assert result["similarity"] > 0.9
    assert result["missing_skills"] == []
