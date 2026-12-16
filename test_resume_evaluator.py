
from modules.resume_parser import extract_resume_text
from modules.resume_evaluator import analyze_resume

# Read the sample resume
with open("sample_resume.pdf", "rb") as file:
    resume_text = extract_resume_text(file)

if resume_text:
    print("Resume extracted successfully!")

    # Analyze resume using Groq AI
    analysis = analyze_resume(resume_text)

    if analysis:
        print("\nRESUME ANALYSIS RESULT\n")
        print(analysis)
    else:
        print("Resume analysis failed.")
else:
    print("Could not extract resume text.")
