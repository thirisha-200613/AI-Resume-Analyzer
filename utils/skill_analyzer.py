def extract_skills(resume_text):

    skills = [
        "Python",
        "Java",
        "SQL",
        "HTML",
        "CSS",
        "JavaScript",
        "Machine Learning",
        "Data Analysis",
        "Flask",
        "Django",
        "NumPy",
        "Pandas",
        "AWS",
        "Git"
    ]

    found_skills = []

    for skill in skills:
        if skill.lower() in resume_text.lower():
            found_skills.append(skill)

    return found_skills