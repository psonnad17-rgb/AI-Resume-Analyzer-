import re
import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from pypdf import PdfReader
from docx import Document

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")

JOBS = [
    {"role": "Python Developer", "skills": ["Python", "SQL", "Git", "Django", "REST API"],
     "description": "Build backend applications using Python, Django, SQL databases, Git and REST APIs."},
    {"role": "Java Developer", "skills": ["Java", "OOP", "SQL", "Spring", "Git"],
     "description": "Develop software using Java, object oriented programming, SQL, Spring framework and Git."},
    {"role": "Data Analyst", "skills": ["Python", "SQL", "Excel", "Power BI", "Statistics"],
     "description": "Analyze data using Python, SQL, Excel, statistics, dashboards and Power BI."},
    {"role": "Machine Learning Intern", "skills": ["Python", "Machine Learning", "Pandas", "NumPy", "Scikit-learn"],
     "description": "Create machine learning models using Python, pandas, numpy, scikit-learn and data preprocessing."},
    {"role": "Frontend Developer", "skills": ["HTML", "CSS", "JavaScript", "React", "Git"],
     "description": "Create responsive web interfaces using HTML, CSS, JavaScript, React and Git."},
    {"role": "Software Testing Intern", "skills": ["Testing", "Python", "Java", "Selenium", "SQL"],
     "description": "Test software applications, write test cases and use Selenium, Python, Java and SQL."},
    {"role": "Database Developer", "skills": ["SQL", "MySQL", "DBMS", "Python", "Database Design"],
     "description": "Design and manage databases using SQL, MySQL, DBMS concepts and database design."},
]

SKILL_ALIASES = {
    "python": ["python"], "java": ["java"], "c": [r"\bc\b", "c programming"],
    "sql": ["sql"], "mysql": ["mysql"], "html": ["html"], "css": ["css"],
    "javascript": ["javascript", "java script"], "react": ["react"],
    "machine learning": ["machine learning", "ml"], "pandas": ["pandas"],
    "numpy": ["numpy"], "scikit-learn": ["scikit-learn", "sklearn"],
    "excel": ["excel", "ms excel"], "power bi": ["power bi"],
    "statistics": ["statistics"], "django": ["django"], "spring": ["spring boot", "spring framework"],
    "git": ["git", "github"], "rest api": ["rest api", "restful api"],
    "oop": ["oop", "object oriented programming"], "dbms": ["dbms", "database management system"],
    "selenium": ["selenium"], "testing": ["software testing", "testing", "test cases"],
    "database design": ["database design"], "communication": ["communication skills"],
}

def extract_text(uploaded_file):
    name = uploaded_file.name.lower()
    if name.endswith(".pdf"):
        reader = PdfReader(uploaded_file)
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    if name.endswith(".docx"):
        doc = Document(uploaded_file)
        return "\n".join(p.text for p in doc.paragraphs)
    if name.endswith(".txt"):
        return uploaded_file.getvalue().decode("utf-8", errors="ignore")
    raise ValueError("Please upload a PDF, DOCX or TXT file.")

def find_skills(text):
    lower = text.lower()
    found = []
    for skill, patterns in SKILL_ALIASES.items():
        if any(re.search(p, lower) for p in patterns):
            found.append(skill.title() if skill != "oop" else "OOP")
    return sorted(set(found))

def score_jobs(resume_text, resume_skills):
    vectorizer = TfidfVectorizer(stop_words="english")
    corpus = [resume_text] + [j["description"] for j in JOBS]
    matrix = vectorizer.fit_transform(corpus)
    similarities = cosine_similarity(matrix[0:1], matrix[1:]).flatten()
    results = []
    skill_set = {s.lower() for s in resume_skills}
    for job, similarity in zip(JOBS, similarities):
        required = {s.lower() for s in job["skills"]}
        matched = sorted(required & skill_set)
        missing = sorted(required - skill_set)
        # Blend text similarity and skill coverage for an understandable demo score.
        coverage = len(matched) / len(required) if required else 0
        score = round((0.55 * float(similarity) + 0.45 * coverage) * 100)
        results.append({
            "Job role": job["role"], "Match score": min(score, 100),
            "Matched skills": ", ".join(matched) if matched else "None detected",
            "Skills to learn": ", ".join(missing) if missing else "No major gaps detected"
        })
    return pd.DataFrame(results).sort_values("Match score", ascending=False)

st.title("📄 AI Resume Analyzer & Job Recommendation System")
st.caption("Upload a resume to identify skills, estimate job matches and discover skills to learn.")
with st.sidebar:
    st.header("How it works")
    st.write("1. Upload your resume.")
    st.write("2. The app extracts text and detects listed skills.")
    st.write("3. TF-IDF and cosine similarity compare it with sample job descriptions.")
    st.write("4. The app ranks roles and highlights missing skills.")
    st.info("Demo prototype: recommendations use a small sample job dataset and are not hiring decisions.")

uploaded = st.file_uploader("Upload your resume", type=["pdf", "docx", "txt"])
if uploaded:
    try:
        resume_text = extract_text(uploaded)
        if not resume_text.strip():
            st.error("No readable text found. If this is a scanned PDF, run OCR first or upload a text-based PDF.")
            st.stop()
        skills = find_skills(resume_text)
        st.success("Resume uploaded and analyzed.")
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("Detected skills")
            if skills:
                st.write(" • ".join(skills))
            else:
                st.warning("No supported skills were detected. Try a resume that lists technical skills clearly.")
        with col2:
            st.subheader("Resume text preview")
            st.text_area("Extracted content", resume_text[:2500], height=180)
        results = score_jobs(resume_text, skills)
        st.subheader("Recommended job roles")
        st.dataframe(results, use_container_width=True, hide_index=True)
        best = results.iloc[0]
        st.metric("Top recommended role", best["Job role"], f'{best["Match score"]}% estimated match')
        st.subheader("Skill gap for the top recommendation")
        st.write(best["Skills to learn"])
        st.caption("Scores are approximate ranking indicators, not probabilities of getting hired. Improve the resume and add relevant projects/certifications where accurate.")
    except Exception as e:
        st.error(f"Could not analyze this file: {e}")
else:
    st.info("Upload a resume to see the working analysis.")
    st.subheader("Sample job roles in this prototype")
    st.write(", ".join(j["role"] for j in JOBS))
