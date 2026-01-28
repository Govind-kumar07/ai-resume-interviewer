from fastapi import FastAPI, UploadFile, File
from utils.resume_parser import extract_text, parse_resume
from models.question_bank import generate_questions

app = FastAPI()

@app.post("/upload-resume/")
async def upload_resume(file: UploadFile = File(...)):
    resume_text = extract_text(file)
    parsed_resume = parse_resume(resume_text)
    questions = generate_questions(parsed_resume)

    return {
        "resume_data": parsed_resume,
        "questions": questions
    }
