from utils.skill_analyzer import extract_skills

resume_text = """
I know Python, SQL, Flask, NumPy and Pandas.
"""

skills = extract_skills(resume_text)

print("Detected Skills:", skills)