
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from resume_analyzer import analyze_jobs, analyze_resume_file, resume_gap

st.set_page_config(page_title="AI Resume & Job Market Insights", layout="wide")

st.title("🤖 AI-Powered Resume & Job Market Insights Dashboard")
st.caption("Analyze job market skills and compare them with your resume to find high-impact gaps.")

DATA_PATH = "data/jobs_sample.csv"

@st.cache_data(show_spinner=False)
def load_jobs():
    return analyze_jobs(DATA_PATH)

st.sidebar.header("Data")
st.sidebar.write("Jobs dataset: `data/jobs_sample.csv`")
st.sidebar.write("Upload your resume (PDF/TXT) on the right →")

try:
    results = load_jobs()
    skills_df = results["skills"]
    trends_df = results["trends"]
except Exception as e:
    st.error(f"Failed to analyze jobs data: {e}")
    st.stop()

col1, col2 = st.columns([1,1])

with col1:
    st.subheader("Top Skills in Job Market")
    top_n = st.slider("How many top skills to show", min_value=5, max_value=30, value=15, step=1)
    top_skills = skills_df.sort_values("count", ascending=False).head(top_n)

    fig1, ax1 = plt.subplots()
    ax1.barh(top_skills["skill"][::-1], top_skills["count"][::-1])
    ax1.set_xlabel("Mentions in job descriptions")
    ax1.set_ylabel("Skill")
    ax1.set_title("Top Skills")
    st.pyplot(fig1)

    st.dataframe(top_skills.reset_index(drop=True))

with col2:
    st.subheader("Skill Trends Over Time (Top 12)")
    if not trends_df.empty and trends_df["month"].notna().any():
        piv = trends_df.pivot_table(index="month", columns="skill", values="total", aggfunc="sum").fillna(0)
        st.line_chart(piv)
        st.caption("Counts per month for each skill (within the top 12 skills).")
    else:
        st.info("No dated job posts in dataset; add 'posted' dates to see trend lines.")

st.markdown("---")
st.subheader("📄 Resume Gap Analyzer")

uploaded = st.file_uploader("Upload your resume (PDF/TXT)", type=["pdf","txt"])
if uploaded is not None:
    r = analyze_resume_file(uploaded)
    st.success(f"Found {len(r['skills'])} skills in your resume.")
    st.write("**Your detected skills**:", ", ".join(sorted(r["skills"])) if r["skills"] else "None detected.")

    gaps = resume_gap(skills_df, r["skills"], k=15)
    st.write("### 🔺 Missing High-Priority Skills")
    st.dataframe(gaps)

    st.write("### 🧠 Categorized Skills (from your resume)")
    st.json(r["categories"])
else:
    st.caption("Upload your resume to see the gap analysis.")
