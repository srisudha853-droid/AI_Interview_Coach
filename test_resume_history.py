
from utils.resume_history import (
    save_resume_interview,
    get_resume_history
)

# Sample interview record
interview_data = {
    "interview_mode": "Technical Interview",
    "total_questions": 5,
    "average_score": 8.0,
    "strengths": ["Python", "SQL"],
    "weaknesses": ["OOP concepts"]
}

# Save interview
save_resume_interview(interview_data)

print("Interview saved successfully!")

# Retrieve history
history = get_resume_history()

print("\nRESUME INTERVIEW HISTORY\n")

for interview in history:
    print("Mode:", interview["interview_mode"])
    print("Questions:", interview["total_questions"])
    print("Average Score:", interview["average_score"])
    print("Date:", interview["date"])
    print("------------------------")
