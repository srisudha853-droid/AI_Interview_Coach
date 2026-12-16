
import pymupdf as fitz


def extract_resume_text(uploaded_file):

    try:
        # Read uploaded PDF
        pdf_bytes = uploaded_file.read()

        # Open PDF using PyMuPDF
        pdf_document = fitz.open(
            stream=pdf_bytes,
            filetype="pdf"
        )

        # Extract text from all pages
        resume_text = ""

        for page in pdf_document:
            resume_text += page.get_text() + "\n"

        pdf_document.close()

        # Check whether text was extracted
        if not resume_text.strip():
            return None

        return resume_text.strip()

    except Exception as e:
        print(f"Resume extraction error: {e}")
        return None
