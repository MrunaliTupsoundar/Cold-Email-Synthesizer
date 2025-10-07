import streamlit as st
from app.extract import extract_keywords, extract_text_from_pdf
from app.email_generator import generate_email
import google.generativeai as genai
import tempfile
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Configure Gemini API key
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

st.set_page_config(page_title="Cold Email Synthesizer", layout="centered")
st.title("📧 Cold Email Synthesizer")

# Input: Resume upload
resume_upload = st.file_uploader("📄 Upload your resume (PDF only)", type=["pdf"])

# Input: Job description or company information
job_desc = st.text_area("💼 Paste the job description or company information here")

resume_text = ""

# Extract text from uploaded PDF
if resume_upload:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(resume_upload.read())
        resume_text = extract_text_from_pdf(tmp_file.name)

# Button to generate cold email
if st.button("✉️ Generate Cold Email"):
    if not resume_text or not job_desc:
        st.error("⚠️ Please provide both a resume and a job description.")
    else:
        # Extract keywords from resume and match to job description
        resume_keywords = extract_keywords(resume_text)
        matched = [kw for kw in resume_keywords if kw.lower() in job_desc.lower()]

        # Generate personalized cold email
        try:
            email = generate_email(resume_text, job_desc, matched)
            st.markdown("### ✅ Generated Cold Email")
            st.write(email)
        except Exception as e:
            st.error(f"❌ Error generating email: {e}")
