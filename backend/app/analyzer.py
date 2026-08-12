"""Deterministic resume/JD analyzer.

Works fully offline: extracts skills with a curated dictionary and measures
document similarity with TF-IDF cosine similarity. Used as the default
engine and as the factual backbone for the LLM engine (the LLM never gets to
invent which skills matched — that is computed here).
"""

import math
import re
from collections import Counter

from .skills import SKILLS

_WORD_RE = re.compile(r"[a-z0-9+#./-]+")

_STOPWORDS = frozenset(
    """a an and are as at be by for from has have in is it its of on or that the
    to was were will with you your we our they this those these their them i my
    me us if then than but not can could should would about into over under out
    up down do does did doing done more most other some such no nor only own so
    very just also both each few who whom which when where why how all any""".split()
)


def _tokenize(text: str) -> list[str]:
    return [t for t in _WORD_RE.findall(text.lower()) if t not in _STOPWORDS]


def _tfidf_cosine(tokens_a: list[str], tokens_b: list[str]) -> float:
    """Cosine similarity between two token lists using a 2-document TF-IDF."""
    if not tokens_a or not tokens_b:
        return 0.0

    tf_a, tf_b = Counter(tokens_a), Counter(tokens_b)
    vocab = set(tf_a) | set(tf_b)

    # IDF over a 2-document corpus, smoothed so shared terms still contribute.
    def idf(term: str) -> float:
        df = (term in tf_a) + (term in tf_b)
        return math.log((2 + 1) / (df + 1)) + 1

    vec_a = {t: (tf_a[t] / len(tokens_a)) * idf(t) for t in vocab}
    vec_b = {t: (tf_b[t] / len(tokens_b)) * idf(t) for t in vocab}

    dot = sum(vec_a[t] * vec_b[t] for t in vocab)
    norm_a = math.sqrt(sum(v * v for v in vec_a.values()))
    norm_b = math.sqrt(sum(v * v for v in vec_b.values()))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


def extract_skills(text: str) -> set[str]:
    """Return canonical skill names found in the text (word-boundary aware)."""
    lowered = text.lower()
    found: set[str] = set()
    for canonical, aliases in SKILLS.items():
        for alias in aliases:
            # Escape the alias and require non-word-ish boundaries around it so
            # short aliases like "go" or "r" don't match inside other words.
            pattern = r"(?<![a-z0-9+#])" + re.escape(alias) + r"(?![a-z0-9+#])"
            if re.search(pattern, lowered):
                found.add(canonical)
                break
    return found


def _suggestions(missing: list[str], matched: list[str], similarity: float) -> list[str]:
    tips: list[str] = []
    if missing:
        top = ", ".join(missing[:5])
        tips.append(
            f"The job description asks for {top} which the resume never mentions. "
            "If you have any experience with these, name them explicitly."
        )
    if similarity < 0.15:
        tips.append(
            "Overall wording overlap is low. Mirror the job description's own vocabulary "
            "when describing your projects — automated screeners match on exact terms."
        )
    if matched:
        tips.append(
            f"Strong overlap on {', '.join(matched[:4])}. Move the projects that prove "
            "these skills to the top of the resume."
        )
    tips.append(
        "Quantify impact where possible (latency reduced, users served, revenue affected) — "
        "matched keywords get you past the screen, numbers get you the interview."
    )
    return tips


def analyze(resume: str, job_description: str) -> dict:
    """Full local analysis. Returns a dict shaped like AnalyzeResponse."""
    resume_skills = extract_skills(resume)
    jd_skills = extract_skills(job_description)

    matched = sorted(resume_skills & jd_skills)
    missing = sorted(jd_skills - resume_skills)
    extra = sorted(resume_skills - jd_skills)

    similarity = _tfidf_cosine(_tokenize(resume), _tokenize(job_description))

    # Skill coverage dominates the score; raw text similarity refines it.
    coverage = len(matched) / len(jd_skills) if jd_skills else 0.0
    score = round(100 * (0.75 * coverage + 0.25 * min(similarity * 2.5, 1.0)))
    score = max(0, min(100, score))

    if jd_skills:
        summary = (
            f"The resume covers {len(matched)} of {len(jd_skills)} skills the job asks for "
            f"({coverage:.0%} coverage) with {similarity:.0%} overall text similarity."
        )
    else:
        summary = (
            "No recognizable technical skills were found in the job description; "
            "the score is based on text similarity alone."
        )

    return {
        "score": score,
        "similarity": round(similarity, 4),
        "matched_skills": matched,
        "missing_skills": missing,
        "extra_skills": extra,
        "suggestions": _suggestions(missing, matched, similarity),
        "summary": summary,
        "engine": "local",
    }
