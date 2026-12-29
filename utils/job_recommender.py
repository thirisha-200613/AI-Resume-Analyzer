def recommend_job_roles(skills):

    job_roles = {
        "Python Developer": [
            "Python", "Flask", "Django", "SQL"
        ],

        "Data Analyst": [
            "Python", "SQL", "Pandas", "NumPy", "Data Analysis"
        ],

        "Machine Learning Engineer": [
            "Python", "Machine Learning", "NumPy", "Pandas"
        ],

        "Web Developer": [
            "HTML", "CSS", "JavaScript", "Flask"
        ],

        "Cloud Engineer": [
            "AWS", "Python", "SQL"
        ],

        "Java Developer": [
            "Java", "SQL"
        ]
    }

    recommendations = []

    for role, required_skills in job_roles.items():

        matched_skills = [
            skill for skill in required_skills
            if skill.lower() in [s.lower() for s in skills]
        ]

        missing_skills = [
            skill for skill in required_skills
            if skill.lower() not in [s.lower() for s in skills]
        ]

        percentage = (
            len(matched_skills) / len(required_skills)
        ) * 100

        recommendations.append({
            "role": role,
            "percentage": round(percentage, 2),
            "matched_skills": matched_skills,
            "missing_skills": missing_skills
        })

    recommendations.sort(
        key=lambda x: x["percentage"],
        reverse=True
    )

    return recommendations