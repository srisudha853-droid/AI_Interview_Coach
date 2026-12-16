
import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()


# ==========================================
# 1. EVALUATE INTERVIEW ANSWER
# ==========================================

def evaluate_resume_answer(question, answer, resume_analysis):

    try:
        client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

        prompt = f"""
        Evaluate the candidate's interview answer.

        Interview Question:
        {question}

        Candidate's Answer:
        {answer}

        Resume Information:
        {json.dumps(resume_analysis, indent=2)}

        Evaluate based on:
        1. Relevance to the question
        2. Technical accuracy
        3. Clarity and explanation
        4. Completeness

        Give:
        - Score out of 10
        - Positive feedback
        - Areas to improve
        - A better sample answer

        Return valid JSON with these keys:
        score, positive_feedback, improvements, sample_answer.
        """

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": "You are an experienced interview evaluator. Evaluate fairly and return only valid JSON."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.3,
            response_format={"type": "json_object"}
        )

        result = response.choices[0].message.content

        return json.loads(result)

    except Exception as e:
        print(f"Answer evaluation error: {e}")
        return None



# ==========================================
# 2. GENERATE PERFORMANCE REPORT
# ==========================================

def generate_performance_report(evaluation_results):

    try:
        if not evaluation_results:
            print("No evaluation results available.")
            return None

        valid_results = []

        for item in evaluation_results:

            if not isinstance(item, dict):
                continue

            try:
                score = float(item.get("score"))

                if 0 <= score <= 10:
                    valid_results.append({
                        "score": score,
                        "positive_feedback": str(
                            item.get("positive_feedback", "")
                        ),
                        "improvements": str(
                            item.get("improvements", "")
                        )
                    })

            except (ValueError, TypeError):
                continue

        if not valid_results:
            print("No valid evaluation scores found.")
            return None

        # Calculate average score
        scores = [
            item["score"] for item in valid_results
        ]

        total_questions = len(valid_results)

        average_score = round(
            sum(scores) / total_questions, 2
        )

        # Determine performance
        if average_score >= 8:
            performance = "Excellent"
        elif average_score >= 6:
            performance = "Good"
        elif average_score >= 4:
            performance = "Average"
        else:
            performance = "Needs Improvement"

        # Collect feedback
        strengths = []
        weaknesses = []

        for item in valid_results:

            if item["positive_feedback"]:
                strengths.append(
                    item["positive_feedback"]
                )

            if item["improvements"]:
                weaknesses.append(
                    item["improvements"]
                )

        report = {
            "total_questions": total_questions,
            "average_score": average_score,
            "performance": performance,
            "strengths": strengths,
            "weaknesses": weaknesses
        }

        print("Performance report generated successfully.")

        return report

    except Exception as e:
        print(f"Performance report error: {e}")
        return None
