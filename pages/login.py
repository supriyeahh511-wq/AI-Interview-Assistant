import streamlit as st
from database import register_user, login_user

st.title("🔐 Login / Signup")

menu = st.selectbox("Select", ["Login", "Signup"])

username = st.text_input("Username")
password = st.text_input("Password", type="password")

if menu == "Signup":
    if st.button("Create Account"):
        register_user(username, password)
        st.success("Account created successfully!")

else:
    if st.button("Login"):
        user = login_user(username, password)

        if user:
            st.success("Login Successful")
        else:
            st.error("Invalid Credentials")