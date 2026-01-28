def skill_questions(skill):
    return [
        f"What is {skill}?",
        f"Explain a real-world use case of {skill}.",
        f"What challenges have you faced while using {skill}?"
    ]

def project_questions(project):
    return [
        f"Explain your project: {project}",
        "What was your role in this project?",
        "What problems did you face and how did you solve them?"
    ]

def generate_questions(resume_data):
    questions = []

    for skill in resume_data.get("skills", []):
        questions.extend(skill_questions(skill))

    for project in resume_data.get("projects", [])[:2]:
        questions.extend(project_questions(project))

    return questions
