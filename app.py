import streamlit as st

# Page Config
st.set_page_config(
    page_title="AI Interview Assistant",
    page_icon="🤖",
    layout="wide"
)

# Load CSS
with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Main UI
st.title("🤖 AI Interview Preparation Assistant")

st.markdown("""
### 🚀 Prepare for Interviews with AI

Practice technical and HR interviews using an AI-powered chatbot.

### ✨ Features
- Real-time AI interview
- Instant answer evaluation
- Technical + HR questions
- Interactive chatbot
- Performance feedback
""")

st.info("Use the sidebar to start your interview.")