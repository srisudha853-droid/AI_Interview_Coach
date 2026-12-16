
from modules.resume_analyzer import generate_performance_report

# Sample evaluation results
results = [
    {
        "score": 8,
        "positive_feedback": "Good technical explanation.",
        "improvements": "Explain concepts with examples."
    },
    {
        "score": 7,
        "positive_feedback": "Good understanding of SQL.",
        "improvements": "Improve query optimization knowledge."
    },
    {
        "score": 9,
        "positive_feedback": "Excellent project explanation.",
        "improvements": "Add more implementation details."
    },
    {
        "score": 6,
        "positive_feedback": "Clear communication.",
        "improvements": "Improve technical accuracy."
    },
    {
        "score": 10,
        "positive_feedback": "Excellent answer.",
        "improvements": "No major improvements needed."
    }
]

report = generate_performance_report(results)

print("\nRESUME INTERVIEW PERFORMANCE REPORT\n")

if report:
    print("Total Questions:", report["total_questions"])
    print("Average Score:", report["average_score"], "/10")
    print("Performance:", report["performance"])

    print("\nStrengths:")
    for item in report["strengths"]:
        print("-", item)

    print("\nAreas for Improvement:")
    for item in report["weaknesses"]:
        print("-", item)
else:
    print("Report generation failed.")
