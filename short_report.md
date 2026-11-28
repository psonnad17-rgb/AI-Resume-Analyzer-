# Short Project Report
## AI Resume Analyzer and Job Recommendation System

### 1. Introduction
The AI Resume Analyzer and Job Recommendation System is a small web application that reads a candidate's resume, identifies selected skills and compares the resume with sample job descriptions. It ranks job roles by estimated relevance and displays skills that may be missing for the top recommendation.

### 2. Problem statement
Students and fresh graduates may find it difficult to identify job roles that match the skills listed in their resumes. Manually comparing a resume with many job descriptions is time-consuming. This prototype demonstrates an automated way to support that comparison.

### 3. Objectives
- Accept resumes in PDF, DOCX and TXT formats.
- Extract readable resume text.
- Identify selected technical skills.
- Compare resume content with job descriptions.
- Rank suitable roles and show possible skill gaps.

### 4. Tools and technologies
Python, Streamlit, scikit-learn, TF-IDF, cosine similarity, PyPDF and python-docx.

### 5. AI concepts used
**Natural Language Processing (NLP):** Resume and job-description text is processed as language data.

**TF-IDF (Term Frequency–Inverse Document Frequency):** Converts text into numerical vectors. Terms that are useful in distinguishing documents receive greater weight.

**Cosine similarity:** Measures the angle-based similarity between the resume vector and each job-description vector. A higher value indicates more similar text.

**Recommendation approach:** The app combines text similarity with the percentage of required skills detected in the resume. It sorts job roles by this estimated score and lists missing skills.

### 6. Working procedure
1. The user uploads a PDF, DOCX or TXT resume.
2. The application extracts the text.
3. A skill detector searches for supported skill names and aliases.
4. TF-IDF converts the resume and sample job descriptions into vectors.
5. Cosine similarity is calculated for each job description.
6. A combined score is calculated using 55% text similarity and 45% skill coverage.
7. The app displays detected skills, ranked job roles, estimated match scores and skill gaps.

### 7. Demonstration / expected output
When a resume containing Python, SQL and machine-learning skills is uploaded, the interface displays the detected skills and ranks the sample roles. Depending on the resume wording, roles such as Machine Learning Intern, Python Developer or Data Analyst may appear near the top. The exact scores depend on the uploaded resume.

### 8. Limitations
- The prototype uses a small sample set of seven job roles, not live job vacancies.
- Skill extraction is based on a predefined keyword list.
- Scanned PDFs require OCR.
- Match scores are approximate ranking indicators, not hiring probabilities.
- The system does not validate education, experience or the truth of resume claims.

### 9. Future enhancements
Add a larger current job dataset, OCR for scanned resumes, more skill aliases, user accounts, downloadable analysis reports, and an optional language-model explanation of recommendations with privacy safeguards.

### 10. Conclusion
The project demonstrates how NLP, TF-IDF, cosine similarity and a simple recommendation method can be combined in a beginner-friendly web application. It helps users understand which sample job roles align with their resume and which skills they may consider developing.
