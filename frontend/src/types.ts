export interface AnalyzeResult {
  score: number;
  similarity: number;
  matched_skills: string[];
  missing_skills: string[];
  extra_skills: string[];
  suggestions: string[];
  summary: string;
  engine: "llm" | "local";
}
