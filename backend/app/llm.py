"""Optional LLM layer.

When OPENAI_API_KEY is set, the summary and suggestions are rewritten by an
OpenAI-compatible chat model. The skill lists and score always come from the
deterministic analyzer so results stay verifiable — the model only adds
qualitative advice, it cannot invent matches.

Environment variables:
    OPENAI_API_KEY   enables this engine
    OPENAI_BASE_URL  optional, any OpenAI-compatible endpoint
    OPENAI_MODEL     optional, defaults to gpt-4o-mini
"""

import json
import os

import httpx

SYSTEM_PROMPT = (
    "You are a blunt, practical resume coach. You are given a resume, a job "
    "description, and a factual skill-match analysis computed by software. "
    "Respond with JSON only: {\"summary\": string, \"suggestions\": string[]}. "
    "The summary is 2-3 sentences on fit. Give 3-5 concrete, specific "
    "suggestions grounded in the provided analysis — never claim a skill "
    "matched or is missing unless the analysis says so."
)


def is_configured() -> bool:
    return bool(os.environ.get("OPENAI_API_KEY"))


async def enhance(resume: str, job_description: str, local_result: dict) -> dict:
    """Return a copy of local_result with LLM-written summary/suggestions.

    Falls back to the local result untouched if the API call fails.
    """
    base_url = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    model = os.environ.get("OPENAI_MODEL", "gpt-4o-mini")

    analysis_facts = {
        "score": local_result["score"],
        "matched_skills": local_result["matched_skills"],
        "missing_skills": local_result["missing_skills"],
        "extra_skills": local_result["extra_skills"],
        "text_similarity": local_result["similarity"],
    }
    user_prompt = (
        f"RESUME:\n{resume[:6000]}\n\nJOB DESCRIPTION:\n{job_description[:6000]}\n\n"
        f"COMPUTED ANALYSIS:\n{json.dumps(analysis_facts)}"
    )

    try:
        async with httpx.AsyncClient(timeout=30) as client:
            response = await client.post(
                f"{base_url}/chat/completions",
                headers={"Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}"},
                json={
                    "model": model,
                    "messages": [
                        {"role": "system", "content": SYSTEM_PROMPT},
                        {"role": "user", "content": user_prompt},
                    ],
                    "response_format": {"type": "json_object"},
                    "temperature": 0.4,
                },
            )
            response.raise_for_status()
            content = response.json()["choices"][0]["message"]["content"]
            parsed = json.loads(content)

        result = dict(local_result)
        if isinstance(parsed.get("summary"), str) and parsed["summary"].strip():
            result["summary"] = parsed["summary"].strip()
        if isinstance(parsed.get("suggestions"), list):
            suggestions = [s.strip() for s in parsed["suggestions"] if isinstance(s, str) and s.strip()]
            if suggestions:
                result["suggestions"] = suggestions
        result["engine"] = "llm"
        return result
    except (httpx.HTTPError, KeyError, ValueError):
        # Any provider hiccup degrades gracefully to the local analysis.
        return local_result
