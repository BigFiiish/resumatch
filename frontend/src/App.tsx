import { useState } from "react";
import { analyze } from "./api";
import ScoreRing from "./components/ScoreRing";
import SkillChips from "./components/SkillChips";
import { SAMPLE_JD, SAMPLE_RESUME } from "./sample";
import type { AnalyzeResult } from "./types";

export default function App() {
  const [resume, setResume] = useState("");
  const [jd, setJd] = useState("");
  const [result, setResult] = useState<AnalyzeResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const canSubmit = resume.trim().length > 0 && jd.trim().length > 0 && !loading;

  async function handleAnalyze() {
    setLoading(true);
    setError(null);
    try {
      setResult(await analyze(resume, jd));
    } catch (err) {
      setError(err instanceof Error ? err.message : "Something went wrong");
    } finally {
      setLoading(false);
    }
  }

  function loadSample() {
    setResume(SAMPLE_RESUME);
    setJd(SAMPLE_JD);
    setResult(null);
    setError(null);
  }

  return (
    <div className="mx-auto max-w-6xl px-4 py-10">
      <header className="mb-10 text-center">
        <h1 className="text-4xl font-bold tracking-tight">
          Resu
          <span className="bg-gradient-to-r from-indigo-400 to-violet-400 bg-clip-text text-transparent">
            Match
          </span>
        </h1>
        <p className="mt-2 text-slate-400">
          Paste a resume and a job description — get a match score, skill gaps, and concrete fixes.
        </p>
      </header>

      <div className="grid gap-4 md:grid-cols-2">
        <label className="flex flex-col gap-2">
          <span className="text-sm font-semibold text-slate-300">Resume</span>
          <textarea
            value={resume}
            onChange={(e) => setResume(e.target.value)}
            placeholder="Paste the resume text here…"
            rows={12}
            className="resize-y rounded-xl border border-slate-800 bg-slate-900/70 p-4 text-sm leading-relaxed outline-none transition focus:border-indigo-500"
          />
        </label>
        <label className="flex flex-col gap-2">
          <span className="text-sm font-semibold text-slate-300">Job description</span>
          <textarea
            value={jd}
            onChange={(e) => setJd(e.target.value)}
            placeholder="Paste the job description here…"
            rows={12}
            className="resize-y rounded-xl border border-slate-800 bg-slate-900/70 p-4 text-sm leading-relaxed outline-none transition focus:border-violet-500"
          />
        </label>
      </div>

      <div className="mt-5 flex flex-wrap items-center justify-center gap-3">
        <button
          onClick={handleAnalyze}
          disabled={!canSubmit}
          className="rounded-xl bg-gradient-to-r from-indigo-500 to-violet-500 px-8 py-3 font-semibold shadow-lg shadow-indigo-500/20 transition hover:brightness-110 disabled:cursor-not-allowed disabled:opacity-40"
        >
          {loading ? "Analyzing…" : "Analyze match"}
        </button>
        <button
          onClick={loadSample}
          className="rounded-xl border border-slate-700 px-5 py-3 text-sm text-slate-300 transition hover:border-slate-500"
        >
          Try a sample
        </button>
      </div>

      {error && (
        <p className="mt-6 rounded-xl border border-rose-500/40 bg-rose-500/10 p-4 text-center text-sm text-rose-300">
          {error}
        </p>
      )}

      {result && (
        <section className="mt-10 grid gap-6 lg:grid-cols-[auto_1fr]">
          <div className="flex flex-col items-center gap-4 rounded-2xl border border-slate-800 bg-slate-900/60 p-8">
            <ScoreRing score={result.score} />
            <p className="max-w-56 text-center text-sm text-slate-400">{result.summary}</p>
            <span className="rounded-full border border-slate-700 px-3 py-1 text-xs uppercase tracking-wide text-slate-400">
              engine: {result.engine}
            </span>
          </div>

          <div className="flex flex-col gap-6 rounded-2xl border border-slate-800 bg-slate-900/60 p-8">
            <SkillChips
              title="Matched skills"
              skills={result.matched_skills}
              tone="matched"
              emptyText="No overlapping skills detected."
            />
            <SkillChips
              title="Missing from resume"
              skills={result.missing_skills}
              tone="missing"
              emptyText="Nothing missing — the resume covers every skill in the JD."
            />
            <SkillChips
              title="Bonus skills on resume"
              skills={result.extra_skills}
              tone="extra"
              emptyText="No extra skills beyond the JD."
            />

            <div>
              <h3 className="mb-2 text-sm font-semibold uppercase tracking-wide text-slate-400">
                Suggestions
              </h3>
              <ul className="space-y-2">
                {result.suggestions.map((tip) => (
                  <li key={tip} className="flex gap-2 text-sm leading-relaxed text-slate-300">
                    <span className="mt-0.5 text-indigo-400">→</span>
                    {tip}
                  </li>
                ))}
              </ul>
            </div>
          </div>
        </section>
      )}

      <footer className="mt-14 text-center text-xs text-slate-600">
        Runs fully offline with a TF-IDF analyzer — add an OpenAI key for AI-written advice.
      </footer>
    </div>
  );
}
