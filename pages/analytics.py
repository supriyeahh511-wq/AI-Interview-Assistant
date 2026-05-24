import streamlit as st
import pandas as pd
import plotly.express as px

# PAGE CONFIG
st.set_page_config(
    page_title="Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# LOAD CSS
with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.title("📊 Interview Analytics Dashboard")

# CHECK IF DATA EXISTS
if "chat_history" not in st.session_state:

    st.warning("No interview data found.")

else:

    data = st.session_state.chat_history

    if len(data) == 0:

        st.warning("Complete an interview first.")

    else:

        # CREATE DATAFRAME
        df = pd.DataFrame(data)

        st.subheader("📄 Interview Data")

        st.dataframe(df)

        # SCORE CHART
        st.subheader("📈 Score Analysis")

        fig = px.line(
            df,
            x=df.index + 1,
            y="Score",
            markers=True,
            title="Performance Per Question"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # BAR CHART
        st.subheader("📊 Score Distribution")

        bar_fig = px.bar(
            df,
            x=df.index + 1,
            y="Score",
            title="Question-wise Scores"
        )

        st.plotly_chart(
            bar_fig,
            use_container_width=True
        )

        # METRICS
        avg_score = df["Score"].mean()

        highest_score = df["Score"].max()

        lowest_score = df["Score"].min()

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "📊 Average Score",
            f"{avg_score:.1f}/10"
        )

        col2.metric(
            "🔥 Highest Score",
            highest_score
        )

        col3.metric(
            "⚠ Lowest Score",
            lowest_score
        )

        # WEAK AREA DETECTION
        st.subheader("🧠 Performance Insights")

        if avg_score >= 8:

            st.success(
                "Excellent performance overall!"
            )

        elif avg_score >= 5:

            st.warning(
                "Good performance, but improvement needed."
            )

        else:

            st.error(
                "You need more interview practice."
            )