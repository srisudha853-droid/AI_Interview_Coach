
import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()


def analyze_resume(resume_text):

    try:
        client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

        prompt = f"""
        Analyze the following resume and identify:

        1. Technical Skills
        2. Programming Languages
        3. Education
        4. Projects
        5. Internships
        6. Certifications
        7. Strengths
        8. Areas for Improvement

        Return the information using the requested JSON structure.

        Resume:
        {resume_text}
        """

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": "You are a resume analyzer. Return only valid JSON. Do not include Markdown or explanations."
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

        analysis = json.loads(result)

        return analysis

    except Exception as e:
        print(f"Resume analysis error: {e}")
        return None

