
from modules.resume_parser import extract_resume_text
from modules.resume_evaluator import analyze_resume
from modules.resume_questions import generate_resume_questions
from modules.resume_analyzer import evaluate_resume_answer

# Step 1: Extract resume
with open("sample_resume.pdf", "rb") as file:
    resume_text = extract_resume_text(file)

if resume_text:

    # Step 2: Analyze resume
    analysis = analyze_resume(resume_text)

    if analysis:

        # Step 3: Generate a technical question
        questions = generate_resume_questions(
            analysis,
            "Technical Interview"
        )

        if questions:

            question = questions["questions"][0]["question"]

            print("\nINTERVIEW QUESTION:")
            print(question)

            # Step 4: Enter your answer
            answer = input("\nEnter your answer: ")

            # Step 5: Evaluate answer
            result = evaluate_resume_answer(
                question,
                answer,
                analysis
            )

            if result:
                print("\nANSWER EVALUATION")
                print("Score:", result["score"], "/10")
                print("Positive Feedback:", result["positive_feedback"])
                print("Improvements:", result["improvements"])
                print("Sample Answer:", result["sample_answer"])
            else:
                print("Answer evaluation failed.")

        else:
            print("Question generation failed.")

    else:
        print("Resume analysis failed.")

else:
    print("Resume extraction failed.")
