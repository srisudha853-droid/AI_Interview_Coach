
from modules.resume_parser import extract_resume_text
from modules.resume_evaluator import analyze_resume
from modules.resume_questions import generate_resume_questions

# Step 1: Extract resume
with open("sample_resume.pdf", "rb") as file:
    resume_text = extract_resume_text(file)

# Step 2: Analyze resume
if resume_text:
    analysis = analyze_resume(resume_text)

    if analysis:
        # Step 3: Generate questions
        mode = "Technical Interview"

        result = generate_resume_questions(
            analysis,
            mode
        )

        if result:
            print("\nGENERATED INTERVIEW QUESTIONS\n")

            for index, item in enumerate(
                result["questions"], start=1
            ):
                print(f"\nQuestion {index}: {item['question']}")
                print(f"Category: {item['category']}")
                print(f"Source: {item['source']}")

        else:
            print("Question generation failed.")

    else:
        print("Resume analysis failed.")

else:
    print("Resume extraction failed.")
