import streamlit as st

st.title("📊 Dashboard")

role = st.selectbox(
    "Select Interview Role",
    [
        "Python Developer",
        "Java Developer",
        "Frontend Developer",
        "Data Analyst",
        "HR"
    ]
)

st.session_state["selected_role"] = role

st.success(f"Selected Role: {role}")