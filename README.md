# AI Resume Analyzer and Job Recommendation System

## Run the application
1. Install Python 3.10 or later.
2. Extract this ZIP and open a terminal in this folder.
3. Install dependencies:
   `pip install -r requirements.txt`
4. Start the web app:
   `streamlit run app.py`
5. Open the local URL shown in the terminal (usually http://localhost:8501).
6. Upload a text-based PDF, DOCX or TXT resume.

## Features
- Resume text extraction (PDF, DOCX, TXT)
- Basic technical-skill detection
- TF-IDF + cosine-similarity comparison against sample job descriptions
- Ranked job recommendations and missing-skill suggestions

## Notes
This is an educational prototype. It uses a small manually prepared job dataset and keyword-based skill extraction. It does not verify claims, predict hiring outcomes, or replace human review. Scanned PDFs need OCR before text can be extracted.
