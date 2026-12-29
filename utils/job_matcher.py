def match_job_skills(resume_skills, job_description):

    required_skills = [
        "Python",
        "SQL",
        "Flask",
        "Machine Learning",
        "Pandas",
        "NumPy",
        "Java",
        "AWS",
        "Git",
        "Data Analysis"
    ]

    job_description = job_description.lower()

    job_skills = [
        skill for skill in required_skills
        if skill.lower() in job_description
    ]

    matched_skills = []
    missing_skills = []

    for skill in job_skills:
        if skill in resume_skills:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    if not job_skills:
        match_percentage = 0
    else:
        match_percentage = (
            len(matched_skills) / len(job_skills)
        ) * 100

    return matched_skills, missing_skills, match_percentage