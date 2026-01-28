import pdfplumber
from docx import Document
from utils.skill_extractor import extract_skills, extract_projects

def extract_text(file):
    if file.filename.endswith(".pdf"):
        with pdfplumber.open(file.file) as pdf:
            text = ""
            for page in pdf.pages:
                text += page.extract_text() or ""
            return text

    elif file.filename.endswith(".docx"):
        doc = Document(file.file)
        return "\n".join(p.text for p in doc.paragraphs)

    return ""

def parse_resume(text):
    return {
        "skills": extract_skills(text),
        "projects": extract_projects(text),
        "experience": "Intern" if "intern" in text.lower() else "Fresher"
    }
