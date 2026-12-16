
import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()


def generate_resume_question(
    resume_analysis,
    interview_mode,
    previous_questions=None
):
    try:
        client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

        if previous_questions is None:
            previous_questions = []

        question_number = len(previous_questions) + 1

        prompt = f"""
        You are an experienced professional interviewer.

        Generate EXACTLY ONE interview question.

        Interview Mode: {interview_mode}
        Question Number: {question_number}

        Resume Analysis:
        {json.dumps(resume_analysis, indent=2)}

        Previously Asked Questions:
        {json.dumps(previous_questions, indent=2)}

        IMPORTANT RULES:

        1. Generate only ONE question, never multiple questions.
        2. Do not repeat any previously asked question.
        3. Questions must be relevant to the candidate's resume.
        4. Do not assume a technology was used in a project
           unless the resume explicitly connects it to that project.
        5. Distinguish between listed skills and project experience.

        INTERVIEW MODE RULES:

        - HR Interview:
          Ask HR questions about introduction, motivation,
          strengths, weaknesses, teamwork, communication,
          career goals and workplace situations.
          Category must be "HR".

        - Technical Interview:
          Ask technical questions about actual skills,
          programming languages, databases and technologies.
          Category must be "Technical".

        - Both HR + Technical:
          Alternate between HR and Technical questions.
          Start with HR, then Technical, and continue alternating.

        - Project-Based Interview:
          Ask questions specifically about the candidate's
          actual projects, their objectives, technologies,
          implementation and challenges.
          Category must be "Project-Based".

        SOURCE RULE:
        Identify the exact resume skill, project,
        education or section related to the question.

        Return ONLY valid JSON in this format:

        {{
            "question": "Your interview question",
            "category": "HR",
            "source": "Resume section or project name"
        }}
        """

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a professional interviewer. "
                        "Generate exactly one relevant question. "
                        "Return only valid JSON."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.5,
            response_format={"type": "json_object"}
        )

        result = response.choices[0].message.content

        question_data = json.loads(result)

        if not question_data.get("question"):
            return None

        return question_data

    except Exception as e:
        print(f"Question generation error: {e}")
        return None

