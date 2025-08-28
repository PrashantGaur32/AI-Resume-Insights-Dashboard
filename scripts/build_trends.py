
import pandas as pd
from pathlib import Path
from resume_analyzer import analyze_jobs

ROOT = Path(__file__).resolve().parents[1]
jobs_path = ROOT / "data" / "jobs_sample.csv"
out_dir = ROOT / "outputs"
out_dir.mkdir(exist_ok=True, parents=True)

res = analyze_jobs(str(jobs_path))
res["skills"].to_csv(out_dir / "top_skills.csv", index=False)
res["trends"].to_csv(out_dir / "skill_trends.csv", index=False)

print("Generated:", out_dir / "top_skills.csv", "and", out_dir / "skill_trends.csv")
