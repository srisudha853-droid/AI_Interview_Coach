
import json
import os
from datetime import datetime

HISTORY_FILE = "resume_interview_history.json"


def load_resume_history():

    if not os.path.exists(HISTORY_FILE):
        return []

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return []


def save_resume_interview(interview_data):

    history = load_resume_history()

    interview_data["date"] = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    history.append(interview_data)

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)


def get_resume_history():

    return load_resume_history()
