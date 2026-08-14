# ResuMatch

**Score any resume against any job description — see the match, the gaps, and how to fix them.**

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=black)
![TypeScript](https://img.shields.io/badge/TypeScript-5-3178C6?logo=typescript&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

Paste a resume and a job description, and ResuMatch returns:

- **A 0–100 match score** driven by skill coverage and TF-IDF text similarity
- **Skill breakdown** — matched, missing from the resume, and bonus skills the JD didn't ask for
- **Concrete suggestions** for improving the resume for that specific posting
- **Optional AI coaching** — plug in any OpenAI-compatible API key and the summary/suggestions are written by an LLM, grounded in the deterministic analysis (the model can't invent matches)

Works **fully offline by default**: no API key, no accounts, no data leaves your machine.

**Live:** [resumatch-livid.vercel.app](https://resumatch-livid.vercel.app)

![ResuMatch screenshot](docs/screenshot.png)

## How it works

```
┌────────────────┐   POST /api/analyze   ┌─────────────────────────────┐
│  React + TS UI │ ────────────────────▶ │  FastAPI                    │
│  (Vite,        │                       │                             │
│   Tailwind)    │ ◀──────────────────── │  1. skill extraction        │
└────────────────┘    score + skills     │     (curated dictionary,    │
                      + suggestions      │      word-boundary aware)   │
                                         │  2. TF-IDF cosine similarity│
                                         │  3. optional LLM rewrite of │
                                         │     summary & suggestions   │
                                         └─────────────────────────────┘
```

The scoring is intentionally two-layered:

1. **Deterministic core** (`backend/app/analyzer.py`) — extracts skills with a curated alias dictionary (word-boundary aware, so "go" never matches inside "google"), computes TF-IDF cosine similarity from scratch (no ML dependencies), and combines skill coverage (75%) with text similarity (25%) into the score.
2. **Optional LLM layer** (`backend/app/llm.py`) — when `OPENAI_API_KEY` is set, an LLM rewrites the summary and suggestions using the computed facts as ground truth, and degrades gracefully back to the local engine on any provider error.

## Quickstart

### Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate        # Windows — use `source .venv/bin/activate` on macOS/Linux
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173 and click **Try a sample**.

### Optional: enable AI suggestions

```bash
cd backend
copy .env.example .env        # then set OPENAI_API_KEY
```

Any OpenAI-compatible endpoint works (set `OPENAI_BASE_URL` to point at Ollama, vLLM, etc.).

## Tests

```bash
cd backend
pytest
```

Covers skill extraction (including word-boundary edge cases), score direction and bounds, and degenerate inputs.

## Tech stack

| Layer    | Choices                                                       |
| -------- | ------------------------------------------------------------- |
| Frontend | React 19, TypeScript, Vite, Tailwind CSS 4                    |
| Backend  | Python 3.11+, FastAPI, Pydantic v2, httpx                     |
| AI       | OpenAI-compatible chat completions, deterministic fallback    |
| CI       | GitHub Actions — pytest + frontend type-check and build       |
| Hosting  | Vercel — Vite static UI + FastAPI `/api` on one domain        |

## Deploy

Production is at [resumatch-livid.vercel.app](https://resumatch-livid.vercel.app). The Vite app and FastAPI analyzer share that URL (`POST /api/analyze`). Demo mode needs no API key; set `OPENAI_API_KEY` on the Vercel project for LLM-written advice.

```bash
npx vercel --prod
```

## License

[MIT](LICENSE)
