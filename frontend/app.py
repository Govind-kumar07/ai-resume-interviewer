import streamlit as st
import requests

st.set_page_config(page_title="AI Resume Interviewer")

st.title("🤖 AI Resume-Based Interviewer")

file = st.file_uploader("Upload your Resume (PDF/DOCX)")

if file:
    with st.spinner("Analyzing resume..."):
        response = requests.post(
            "http://localhost:8000/upload-resume/",
            files={"file": file}
        )

    if response.status_code == 200:
        data = response.json()

        st.subheader("📌 Extracted Resume Data")
        st.json(data["resume_data"])

        st.subheader("🧠 Interview Questions")
        for q in data["questions"]:
            st.write("👉", q)
    else:
        st.error("Error processing resume")
