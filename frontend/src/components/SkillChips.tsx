interface SkillChipsProps {
  title: string;
  skills: string[];
  tone: "matched" | "missing" | "extra";
  emptyText: string;
}

const TONE_CLASSES: Record<SkillChipsProps["tone"], string> = {
  matched: "border-emerald-500/40 bg-emerald-500/10 text-emerald-300",
  missing: "border-rose-500/40 bg-rose-500/10 text-rose-300",
  extra: "border-slate-500/40 bg-slate-500/10 text-slate-300",
};

export default function SkillChips({ title, skills, tone, emptyText }: SkillChipsProps) {
  return (
    <div>
      <h3 className="mb-2 text-sm font-semibold uppercase tracking-wide text-slate-400">
        {title}
        <span className="ml-2 rounded-full bg-slate-800 px-2 py-0.5 text-xs text-slate-300">
          {skills.length}
        </span>
      </h3>
      {skills.length === 0 ? (
        <p className="text-sm text-slate-500">{emptyText}</p>
      ) : (
        <ul className="flex flex-wrap gap-2">
          {skills.map((skill) => (
            <li
              key={skill}
              className={`rounded-full border px-3 py-1 text-sm ${TONE_CLASSES[tone]}`}
            >
              {skill}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
