from utils.job_matcher import match_job_skills

resume_skills = ["Python", "SQL", "Flask", "Pandas"]

job_description = """
We are looking for Python, SQL, Flask and AWS skills.
"""

matched, missing, score = match_job_skills(
    resume_skills,
    job_description
)

print("Matched Skills:", matched)
print("Missing Skills:", missing)
print("Match Score:", round(score, 2), "%")