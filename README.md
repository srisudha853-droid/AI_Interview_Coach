# AI Interview Coach

An AI-powered interview preparation platform built using Python, Streamlit, and the Groq API. It helps users prepare for technical and HR interviews through AI-generated questions, answer evaluation, personalized feedback, and performance tracking.

## Features

### Interview Preparation
- Generate role-specific interview questions.
- AI-powered answer evaluation.
- Personalized feedback and sample answers.
- Score tracking and performance analysis.
- Interview history and performance dashboard.
- Score trend visualization.

### Resume Analyzer
- Upload and analyze PDF resumes.
- Generate resume-based interview questions.
- Support for HR, Technical, Combined, and Project-Based interviews.
- Evaluate answers with AI-powered feedback.
- Track interview scores and generate performance reports.

## Technologies Used

- Python
- Streamlit
- Groq API
- Pandas
- PyMuPDF
- Python-dotenv

## Project Structure

```text
AI_Interview_Coach/
│
├── modules/
│   ├── resume_analyzer.py
│   ├── resume_evaluator.py
│   ├── resume_parser.py
│   └── resume_questions.py
│
├── pages/
│   └── 2_Resume_Analyzer.py
│
├── utils/
│   ├── __init__.py
│   ├── resume_history.py
│   └── ui.py
│
├── app.py
├── style.css
├── requirements.txt
├── .env
└── README.md
```

## Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/srisudha853-droid/AI_Interview_Coach.git
cd AI_Interview_Coach
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Configure the Groq API key**

Create a `.env` file in the project root directory and add:

```env
GROQ_API_KEY=your_api_key
```

Get your API key from [Groq Console](https://console.groq.com/).

**4. Run the application**

```bash
streamlit run app.py
```

## Future Enhancements

- Advanced interview analytics.
- More interview categories and customization.
- Improved resume analysis and feedback.

## Author

**Kavya Sri Sudha**

GitHub: [srisudha853-droid](https://github.com/srisudha853-droid)
