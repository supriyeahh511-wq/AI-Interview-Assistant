import streamlit as st

st.title("📑 Interview Report")

if "feedback" in st.session_state:
    st.write(st.session_state["feedback"])
else:
    st.warning("No interview report available.")