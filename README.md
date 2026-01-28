# AI Resume-Based Interviewer 🤖

An AI-powered application that analyzes a candidate’s resume and dynamically
generates personalized interview questions based on skills and projects.

## 🚀 Features
- Resume upload (PDF/DOCX)
- Resume parsing and skill extraction
- Resume-based interview questions
- FastAPI backend
- Streamlit frontend UI

## 🛠 Tech Stack
- Python
- FastAPI
- Streamlit

## ▶ How to Run Locally
```bash
pip install -r requirements.txt
uvicorn backend.main:app --reload
streamlit run frontend/app.py
