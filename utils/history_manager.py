import json
import os
from datetime import datetime

HISTORY_FILE = "analysis_history.json"


def save_history(skills, matched, missing, score):

    history = []

    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as file:
            try:
                history = json.load(file)
            except json.JSONDecodeError:
                history = []

    record = {
        "date": datetime.now().strftime("%d-%m-%Y %H:%M"),
        "skills": skills,
        "matched": matched,
        "missing": missing,
        "score": round(score, 2)
    }

    history.append(record)

    with open(HISTORY_FILE, "w") as file:
        json.dump(history, file, indent=4)

    return history