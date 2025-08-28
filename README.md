# 🚀 AI-Powered Resume & Job Market Insights Dashboard

An **AI + Data Analytics** project that extracts skills from **resumes & job descriptions**, identifies **top in-demand skills**, and compares them with **your resume** to suggest missing skills.  
Designed to look like a **1-month product**, but you can ship an MVP in **1 day**.

## 🔑 Features
- 📊 Skill trends from job descriptions (by month/quarter)
- 🧠 AI-like skill categorization into **Technical, Tools, Business, Soft Skills**
- 🎯 Resume Gap Analyzer: upload a resume (PDF/TXT) → instant missing-skill insights
- ⚙️ CI (GitHub Actions): auto-generate trend reports on each push (saved as artifacts)
- 🖥️ Streamlit app for a clean, interactive demo

## ▶️ Quickstart (Local)
```bash
python -m venv .venv && source .venv/bin/activate  # (Windows) .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## 🧠 Prompts To Go Faster
- Categorize skills into: Technical, Tools, Business, Soft Skills (return JSON).
- Create resume bullets that include missing skills with measurable impact.

## 👤 Author
**Prashant Gaur** — Data Analyst | AI Enthusiast
