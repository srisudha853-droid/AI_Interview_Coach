import streamlit as st

from modules.resume_parser import extract_resume_text
from modules.resume_evaluator import analyze_resume
from modules.resume_questions import generate_resume_question
from modules.resume_analyzer import (
    evaluate_resume_answer,
    generate_performance_report
)
from utils.resume_history import (
    get_resume_history,
    save_resume_interview
)
from utils.ui import (
    load_css, icon, esc, body, page_header, section_heading, card, info_card,
    question_card, metric_card, render_analysis, render_evaluation,
)


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

load_css()

MAX_RESUME_QUESTIONS = 5

# Interview mode metadata (display only; the mode strings are unchanged)
MODE_INFO = {
    "HR Interview": ("users", "Behavioral and culture-fit questions based on your background."),
    "Technical Interview": ("cpu", "Skill-focused questions drawn from your technical experience."),
    "Both HR + Technical": ("layers", "A balanced mix of HR and technical questions."),
    "Project-Based Interview": ("git-branch", "Deep-dive questions about the projects on your resume."),
}

# ==========================================
# INITIALIZE RESUME INTERVIEW SESSION STATE
# ==========================================

if "resume_previous_questions" not in st.session_state:
    st.session_state.resume_previous_questions = []

if "resume_evaluation_results" not in st.session_state:
    st.session_state.resume_evaluation_results = []

if "resume_current_question" not in st.session_state:
    st.session_state.resume_current_question = None

if "resume_current_evaluation" not in st.session_state:
    st.session_state.resume_current_evaluation = None

if "resume_interview_completed" not in st.session_state:
    st.session_state.resume_interview_completed = False

if "resume_performance_report" not in st.session_state:
    st.session_state.resume_performance_report = None

if "resume_interview_mode" not in st.session_state:
    st.session_state.resume_interview_mode = None


page_header(
    "AI Resume Analyzer",
    "Discover your strengths, analyze your resume, and prepare for personalized interviews.",
    "file-text",
)


# ==========================================
# 1. UPLOAD RESUME
# ==========================================

section_heading("Upload Your Resume", "upload", number=1)

with st.container(border=True):

    st.markdown(
        f'<div class="upload-hint">{icon("file-text", 22, "#A78BFA")}'
        '<div><strong>Drop your resume here</strong>'
        '<span>Supported format: PDF (text-based, up to 200MB). '
        'Your skills, education and projects are extracted automatically.</span></div></div>',
        unsafe_allow_html=True,
    )

    uploaded_file = st.file_uploader(
        "Choose your resume (PDF)",
        type=["pdf"]
    )

    if uploaded_file is not None:

        st.success("Resume uploaded successfully!")

        if st.button("Analyze My Resume"):

            with st.spinner("Extracting resume content..."):

                resume_text = extract_resume_text(uploaded_file)

            if resume_text:

                st.session_state.resume_text = resume_text

                st.success("Resume text extracted successfully!")

                # ==========================================
                # 2. AI RESUME ANALYSIS
                # ==========================================

                with st.spinner("AI is analyzing your resume..."):

                    resume_analysis = analyze_resume(resume_text)

                if resume_analysis:

                    st.session_state.resume_analysis = resume_analysis

                    st.success("AI Resume Analysis Completed!")

                else:
                    st.error(
                        "Resume analysis failed. Please try again."
                    )

            else:
                st.error(
                    "Unable to extract text. "
                    "Please upload a text-based PDF resume."
                )

# ==========================================
# RESUME ANALYSIS RESULTS (kept on screen across reruns)
# ==========================================

if "resume_analysis" in st.session_state:

    section_heading("Your Resume Analysis", "sparkles")

    render_analysis(st.session_state.resume_analysis)

    if "resume_text" in st.session_state:
        with st.expander("View Extracted Resume Text"):
            st.text(st.session_state.resume_text)


# ==========================================
# 3. SELECT INTERVIEW MODE
# ==========================================

st.divider()

section_heading("Choose Your Interview Mode", "target", number=2)

if "resume_analysis" not in st.session_state:

    info_card("Analyze your resume first to unlock the interview modes.", "file-text")

if "resume_analysis" in st.session_state:

    mode_options = list(MODE_INFO.keys())

    try:
        interview_mode = st.radio(
            "Select the type of interview you want to practice:",
            mode_options,
            captions=[MODE_INFO[m][1] for m in mode_options],
            key="resume_mode_selector"
        )
    except TypeError:
        # Older Streamlit without radio captions
        interview_mode = st.radio(
            "Select the type of interview you want to practice:",
            mode_options,
            format_func=lambda m: f"{m} - {MODE_INFO[m][1]}",
            key="resume_mode_selector"
        )

    mode_icon, mode_desc = MODE_INFO[interview_mode]
    st.markdown(
        f'<div class="card accent mode-selected">{icon(mode_icon, 24, "#00E5FF")}'
        f'<div><span class="mode-label">Selected Mode</span>'
        f'<strong>{esc(interview_mode)}</strong></div></div>',
        unsafe_allow_html=True,
    )

    if st.button("Start Interview"):

        # Reset previous interview
        st.session_state.resume_previous_questions = []
        st.session_state.resume_evaluation_results = []
        st.session_state.resume_current_question = None
        st.session_state.resume_current_evaluation = None
        st.session_state.resume_interview_completed = False

        st.session_state.resume_interview_mode = interview_mode

        with st.spinner("Generating your first question..."):

            question_data = generate_resume_question(
                st.session_state.resume_analysis,
                interview_mode,
                []
            )

        if question_data:

            st.session_state.resume_current_question = question_data
            st.success("Your interview has started!")

        else:
            st.error("Unable to generate a question. Please try again.")

    # ==========================================
    # 4. DISPLAY CURRENT QUESTION
    # ==========================================

    if st.session_state.get("resume_current_question"):

        current_question = st.session_state.resume_current_question

        answered = len(st.session_state.resume_previous_questions)
        has_evaluation = bool(st.session_state.get("resume_current_evaluation"))
        # After an answer is submitted the question stays on screen: keep its number
        question_number = answered if has_evaluation else answered + 1

        section_heading("Your Interview Question", "message")

        st.progress(min(answered / MAX_RESUME_QUESTIONS, 1.0))

        question_card(
            f"Question {question_number} of {MAX_RESUME_QUESTIONS}",
            current_question.get("category", "General"),
            current_question.get("source", "Resume"),
            current_question["question"],
        )

        # ==========================================
        # 5. SUBMIT AND EVALUATE ANSWER
        # ==========================================

        if not st.session_state.get("resume_current_evaluation"):

            answer = st.text_area(
                "Write your answer here:",
                height=180,
                key="resume_answer_input",
                placeholder="Type your interview answer..."
            )

            if st.button("Submit Answer"):

                if answer.strip():

                    with st.spinner("AI is evaluating your answer..."):

                        evaluation = evaluate_resume_answer(
                            current_question["question"],
                            answer,
                            st.session_state.resume_analysis
                        )

                    if evaluation:

                        st.session_state.resume_current_evaluation = evaluation

                        st.session_state.resume_evaluation_results.append(
                            evaluation
                        )

                        st.session_state.resume_previous_questions.append(
                            current_question["question"]
                        )

                        st.rerun()

                    else:
                        st.error("Answer evaluation failed. Please try again.")

                else:
                    st.warning("Please enter your answer before submitting.")

        # ==========================================
        # 6. DISPLAY ANSWER EVALUATION
        # ==========================================

        evaluation = st.session_state.get(
            "resume_current_evaluation"
        )

        if evaluation:

            st.divider()
            section_heading("Your Answer Evaluation", "bar-chart")

            render_evaluation(
                evaluation.get("score", 0),
                evaluation.get("positive_feedback", ""),
                evaluation.get("improvements", ""),
                evaluation.get("sample_answer", ""),
            )

            # ==========================================
            # 7. NEXT QUESTION OR FINISH INTERVIEW
            # ==========================================

            if not st.session_state.get("resume_interview_completed"):

                if len(st.session_state.resume_previous_questions) < MAX_RESUME_QUESTIONS:

                    if st.button("Next Question"):

                        with st.spinner("Generating your next question..."):

                            next_question = generate_resume_question(
                                st.session_state.resume_analysis,
                                st.session_state.resume_interview_mode,
                                st.session_state.resume_previous_questions
                            )

                        if next_question:

                            st.session_state.resume_current_question = next_question
                            st.session_state.resume_current_evaluation = None

                            st.rerun()

                        else:
                            st.error("Unable to generate the next question. Please try again.")

                else:

                    if st.button("Finish Interview"):

                        report = generate_performance_report(
                            st.session_state.resume_evaluation_results
                        )

                        if report:

                            st.session_state.resume_performance_report = report

                            save_resume_interview({
                                "mode": st.session_state.resume_interview_mode,
                                "questions": st.session_state.resume_previous_questions,
                                "evaluations": st.session_state.resume_evaluation_results,
                                "average_score": report["average_score"],
                                "performance": report["performance"]
                            })

                            st.session_state.resume_interview_completed = True

                            st.success("Interview completed successfully!")

                            st.rerun()

# ==========================================
# 8. DISPLAY FINAL PERFORMANCE REPORT
# ==========================================

if st.session_state.get("resume_interview_completed"):

    report = st.session_state.get("resume_performance_report")

    if report:

        st.divider()
        section_heading("Interview Completed!", "trophy")
        st.markdown(
            '<p class="hero-sub" style="margin-top:-8px;margin-bottom:18px">'
            'Your Final Performance Report</p>',
            unsafe_allow_html=True,
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            metric_card("Total Questions", report["total_questions"], "hash")

        with col2:
            metric_card("Average Score", f'{report["average_score"]}/10', "bar-chart")

        with col3:
            metric_card("Performance", report["performance"], "target")

        try:
            st.progress(max(0.0, min(float(report["average_score"]) / 10, 1.0)))
        except (TypeError, ValueError):
            pass

        left, right = st.columns(2)

        with left:
            card("Your Strengths", body(report["strengths"]), "check-circle", "good")

        with right:
            card("Areas to Improve", body(report["weaknesses"]), "trending-up", "improve")

        st.success("Your interview report has been saved!")

        if st.button("Start New Interview"):

            st.session_state.resume_previous_questions = []
            st.session_state.resume_evaluation_results = []
            st.session_state.resume_current_question = None
            st.session_state.resume_current_evaluation = None
            st.session_state.resume_performance_report = None
            st.session_state.resume_interview_completed = False

            st.rerun()





