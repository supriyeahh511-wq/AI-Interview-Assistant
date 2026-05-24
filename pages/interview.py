import streamlit as st
from gemini_helper import (
    generate_questions,
    evaluate_answer,
    generate_resume_questions
)
from resume_parser import extract_resume_text
from utils import extract_score
import pandas as pd

# PAGE CONFIG
st.set_page_config(
    page_title="AI Interview Assistant",
    page_icon="🤖",
    layout="wide"
)

# LOAD CSS
with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ---------------- SIDEBAR ---------------- #

with st.sidebar:

    st.title("⚡ AI Interview")

    st.markdown("---")

    role = st.selectbox(
        "💼 Select Role",
        [
            "Python Developer",
            "Java Developer",
            "Frontend Developer",
            "Data Analyst",
            "Machine Learning Engineer",
            "HR"
        ]
    )

    difficulty = st.selectbox(
        "📚 Difficulty Level",
        [
            "Beginner",
            "Intermediate",
            "Advanced"
        ]
    )

    interview_type = st.selectbox(
        "🎯 Interview Type",
        [
            "Technical",
            "HR",
            "Mixed"
        ]
    )

    st.markdown("---")

    st.info("AI-powered interview simulator")

    st.markdown("### 🚀 Features")
    st.write("✅ AI Questions")
    st.write("✅ AI Evaluation")
    st.write("✅ Score Tracking")
    st.write("✅ Analytics")
    st.write("✅ Interactive Chat")

    st.markdown("---")

    uploaded_resume = st.file_uploader(
    "📄 Upload Resume (PDF)",
    type=["pdf"]
)

    start_button = st.button("🚀 Start Interview")

# ---------------- MAIN UI ---------------- #

st.title("🤖 AI Interview Preparation Assistant")

st.markdown("""
<div style="
padding:20px;
border-radius:15px;
background: linear-gradient(90deg,#312e81,#1e1b4b);
margin-bottom:20px;
">
<h2 style='color:white;'>🚀 Smart AI Interview Platform</h2>
<p style='color:#cbd5e1;'>
Practice technical and HR interviews with real-time AI feedback.
</p>
</div>
""", unsafe_allow_html=True)

# ---------------- SESSION STATES ---------------- #

if "questions" not in st.session_state:
    st.session_state.questions = []

if "current_question" not in st.session_state:
    st.session_state.current_question = 0

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "scores" not in st.session_state:
    st.session_state.scores = []

if "interview_started" not in st.session_state:
    st.session_state.interview_started = False

# ---------------- START INTERVIEW ---------------- #

if start_button:

    with st.spinner("Generating Interview Questions..."):

        # Resume Based Questions
        if uploaded_resume:

            resume_text = extract_resume_text(
                uploaded_resume
            )

            st.session_state.questions = (
                generate_resume_questions(
                    resume_text,
                    role
                )
            )

        # Normal Questions
        else:

            st.session_state.questions = generate_questions(
                role,
                difficulty,
                interview_type
            )

        st.session_state.current_question = 0
        st.session_state.chat_history = []
        st.session_state.scores = []
        st.session_state.interview_started = True

# ---------------- INTERVIEW FLOW ---------------- #

if st.session_state.interview_started:

    total_questions = len(st.session_state.questions)

    current_index = st.session_state.current_question

    # PROGRESS BAR
    progress = current_index / total_questions

    st.progress(progress)

    st.write(
        f"### Question {current_index + 1} of {total_questions}"
    )

    # SHOW CURRENT QUESTION
    if current_index < total_questions:

        current_question = st.session_state.questions[current_index]

        with st.chat_message("assistant"):
            st.write(current_question)

        answer = st.chat_input("Type your answer here...")

        if answer:

            # USER MESSAGE
            with st.chat_message("user"):
                st.write(answer)

            # AI EVALUATION
            with st.spinner("AI is evaluating your answer..."):

                feedback = evaluate_answer(
                    current_question,
                    answer
                )

            # ASSISTANT FEEDBACK
            with st.chat_message("assistant"):
                st.write(feedback)

            # EXTRACT SCORE
            score = extract_score(feedback)

            st.session_state.scores.append(score)

            # SAVE CHAT
            st.session_state.chat_history.append({

                "Question": current_question,
                "Answer": answer,
                "Feedback": feedback,
                "Score": score

            })

            # NEXT QUESTION
            st.session_state.current_question += 1

            st.rerun()

    # ---------------- INTERVIEW COMPLETE ---------------- #

    else:

        st.success("🎉 Interview Completed!")

        avg_score = sum(st.session_state.scores) / len(
            st.session_state.scores
        )

        # SCORE CARDS
        col1, col2, col3 = st.columns(3)

        col1.metric(
            "📊 Average Score",
            f"{avg_score:.1f}/10"
        )

        col2.metric(
            "✅ Questions Attempted",
            len(st.session_state.questions)
        )

        col3.metric(
            "🔥 Highest Score",
            max(st.session_state.scores)
        )

        st.markdown("---")

        st.subheader("📈 Interview Analytics")

        # DATAFRAME
        df = pd.DataFrame(st.session_state.chat_history)

        st.dataframe(df)

        st.markdown("---")

        st.subheader("📝 Detailed Interview Report")

        for item in st.session_state.chat_history:

            with st.expander(item["Question"]):

                st.markdown("### 👤 Your Answer")
                st.write(item["Answer"])

                st.markdown("### 🤖 AI Feedback")
                st.write(item["Feedback"])

                st.markdown(
                    f"### 📊 Score: {item['Score']}/10"
                )