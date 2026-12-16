
from modules.resume_parser import extract_resume_text

with open("sample_resume.pdf", "rb") as file:
    extracted_text = extract_resume_text(file)

if extracted_text:
    print("Resume text extracted successfully!")
    print(extracted_text)
else:
    print("No text found in the PDF.")

