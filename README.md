# 🚀 AI-Powered Resume & Job Market Insights Dashboard

An **AI + Data Analytics** project that extracts skills from **resumes & job descriptions**, identifies **top in-demand skills**, and compares them with **your resume** to suggest missing skills.  
Designed to look like a **1-month product**, but you can ship an MVP in **1 day**.

🌐 **Live Demo** → [AI Resume Insights Dashboard](https://ai-resume-insights-dashboard.onrender.com/)

---

## 🔑 Features
- 📊 **Skill Trends** — Extract top in-demand skills from job descriptions (monthly/quarterly trends).  
- 🧠 **AI Categorization** — Classifies skills into **Technical, Tools, Business, and Soft Skills**.  
- 🎯 **Resume Gap Analyzer** — Upload your resume (PDF/TXT) → get **instant missing-skill insights**.  
- ⚙️ **CI/CD Automation** — GitHub Actions auto-generate trend reports on each push.  
- 🖥️ **Streamlit Dashboard** — Clean, interactive, and recruiter-friendly interface.  

---

## ▶️ Quickstart (Local Setup)
```bash
# 1️⃣ Clone repo
git clone https://github.com/your-username/ai-resume-insights-dashboard.git
cd ai-resume-insights-dashboard

# 2️⃣ Create virtual environment
python -m venv .venv && source .venv/bin/activate  
# (Windows) .venv\Scripts\activate

# 3️⃣ Install dependencies
pip install -r requirements.txt

# 4️⃣ Run the Streamlit app
streamlit run app.py
