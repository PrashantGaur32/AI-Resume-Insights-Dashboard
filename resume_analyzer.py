
import re
from typing import List, Dict
from collections import Counter
import pandas as pd
from io import BytesIO
from PyPDF2 import PdfReader

SKILL_LIB = {
    "Technical": [
        "python","r","sql","excel","power bi","tableau","matplotlib","seaborn","pandas","numpy",
        "scikit-learn","tensorflow","pytorch","nlp","regex","git","github","linux","bash","docker",
        "azure","aws","gcp","spark","hadoop","airflow","etl","api","rest","graphql"
    ],
    "Tools": [
        "power query","power pivot","dax","ssrs","ssas","ssis","bigquery","redshift","snowflake",
        "looker","databricks","postgresql","mysql","sqlite","jupyter","streamlit","plotly"
    ],
    "Business": [
        "a/b testing","experimentation","kpi","okr","roi","segmentation","cohort analysis",
        "forecasting","retention","churn","lifecycle","attribution","timeseries","time series"
    ],
    "Soft Skills": [
        "communication","stakeholder management","presentation","storytelling","collaboration",
        "problem solving","leadership","mentoring","documentation","project management"
    ]
}

CANON = {k:[s.lower() for s in v] for k,v in SKILL_LIB.items()}
ALL_SKILLS = sorted(set(sum(CANON.values(), [])), key=len, reverse=True)

def _read_pdf_text(file_bytes: bytes) -> str:
    try:
        reader = PdfReader(BytesIO(file_bytes))
        text = []
        for page in reader.pages:
            text.append(page.extract_text() or "")
        return "\n".join(text)
    except Exception:
        return ""

def read_resume_text(uploaded_file) -> str:
    name = getattr(uploaded_file, "name", "").lower()
    if name.endswith(".pdf"):
        return _read_pdf_text(uploaded_file.read())
    elif name.endswith(".txt"):
        return uploaded_file.read().decode("utf-8", errors="ignore")
    else:
        try:
            return uploaded_file.read().decode("utf-8", errors="ignore")
        except Exception:
            return ""

def clean_text(t: str) -> str:
    t = t.lower()
    t = t.replace("&", " and ")
    t = re.sub(r"[^a-z0-9+.\- ]+", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t

def match_skills(text: str) -> List[str]:
    text = clean_text(text)
    found = []
    for skill in ALL_SKILLS:
        pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"
        if re.search(pattern, text):
            found.append(skill)
    return sorted(set(found))

def categorize(skills: List[str]) -> Dict[str, List[str]]:
    buckets = {k: [] for k in SKILL_LIB.keys()}
    for s in skills:
        placed = False
        for cat, lib in CANON.items():
            if s in lib:
                buckets[cat].append(s)
                placed = True
                break
        if not placed:
            buckets.setdefault("Other", []).append(s)
    return {k: sorted(set(v)) for k,v in buckets.items()}

def extract_jobs_skills(df: pd.DataFrame) -> pd.DataFrame:
    if "description" not in df.columns:
        raise ValueError("jobs dataframe must have a 'description' column")
    counts = Counter()
    for desc in df["description"].astype(str).fillna(""):
        skills = match_skills(desc)
        counts.update(skills)
    rows = [{"skill": s, "count": c} for s, c in counts.most_common()]
    return pd.DataFrame(rows)

def add_category_column(skills_df: pd.DataFrame) -> pd.DataFrame:
    cat_map = {}
    for s in skills_df["skill"]:
        for cat, lib in CANON.items():
            if s in lib:
                cat_map[s] = cat
                break
        if s not in cat_map:
            cat_map[s] = "Other"
    out = skills_df.copy()
    out["category"] = out["skill"].map(cat_map)
    return out

def parse_posted_dates(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    if "posted" in df.columns:
        df["posted"] = pd.to_datetime(df["posted"], errors="coerce")
    else:
        df["posted"] = pd.NaT
    return df

def compute_skill_trends(df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    df = parse_posted_dates(df)
    skills_rows = []
    for _, row in df.iterrows():
        desc = str(row.get("description", "") or "")
        posted = row.get("posted", pd.NaT)
        month = pd.NaT
        if isinstance(posted, pd.Timestamp) and not pd.isna(posted):
            month = posted.to_period("M").to_timestamp()
        sks = match_skills(desc)
        for s in sks:
            skills_rows.append({"month": month, "skill": s, "count": 1})
    if not skills_rows:
        return pd.DataFrame(columns=["month","skill","total"])
    tmp = pd.DataFrame(skills_rows)
    top = tmp.groupby("skill")["count"].sum().sort_values(ascending=False).head(top_n).index
    tmp = tmp[tmp["skill"].isin(top)]
    trend = tmp.groupby(["month","skill"])["count"].sum().reset_index(name="total")
    trend = trend.sort_values(["skill","month"])
    return trend

def resume_gap(top_skills_df: pd.DataFrame, resume_skills: List[str], k: int = 15) -> pd.DataFrame:
    top_k = top_skills_df.sort_values("count", ascending=False).head(k)["skill"].tolist()
    resume_set = set(resume_skills)
    missing = [s for s in top_k if s not in resume_set]
    return pd.DataFrame({"missing_skill": missing, "priority": range(1, len(missing)+1)})

def analyze_jobs(jobs_path: str) -> Dict[str, pd.DataFrame]:
    df = pd.read_csv(jobs_path)
    skills_df = extract_jobs_skills(df)
    skills_df = add_category_column(skills_df)
    trends_df = compute_skill_trends(df, top_n=12)
    return {"skills": skills_df, "trends": trends_df}

def analyze_resume_file(uploaded_file) -> Dict[str, list]:
    text = read_resume_text(uploaded_file)
    skills = match_skills(text)
    cats = categorize(skills)
    return {"skills": skills, "categories": cats, "raw_text": text[:5000]}
