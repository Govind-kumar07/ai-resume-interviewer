SKILLS = [
    "python", "sql", "machine learning", "deep learning",
    "nlp", "data science", "power bi", "excel"
]

def extract_skills(text):
    text = text.lower()
    return list(set(skill for skill in SKILLS if skill in text))

def extract_projects(text):
    lines = text.split("\n")
    projects = []
    for line in lines:
        if "project" in line.lower():
            projects.append(line.strip())
    return projects
