import streamlit as st
import os
import json
import base64
from datetime import datetime
from utils.parser import parse_resume
from utils.ats_scoring import calculate_ats_score
from utils.optimization import optimize_resume, generate_cover_letter, optimize_linkedin
from utils.download import download_resume, download_cover_letter
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize session state
if 'resume_text' not in st.session_state:
    st.session_state.resume_text = ""
if 'job_description' not in st.session_state:
    st.session_state.job_description = ""
if 'optimized_resume' not in st.session_state:
    st.session_state.optimized_resume = ""
if 'cover_letter' not in st.session_state:
    st.session_state.cover_letter = ""
if 'linkedin_profile' not in st.session_state:
    st.session_state.linkedin_profile = ""
if 'version_history' not in st.session_state:
    st.session_state.version_history = []

st.set_page_config(page_title="Resume Optimizer AI", page_icon="📄", layout="wide")

# Sidebar
with st.sidebar:
    st.title("📄 Resume Optimizer")
    st.markdown("### Upload Resume")
    uploaded_file = st.file_uploader("Choose a file", type=["pdf", "txt"])
    
    if uploaded_file:
        # Parse the uploaded file
        resume_text = parse_resume(uploaded_file)
        st.session_state.resume_text = resume_text
        st.success("Resume parsed successfully!")
    
    st.markdown("### Job Description")
    job_desc = st.text_area("Paste job description here", height=200)
    st.session_state.job_description = job_desc
    
    st.markdown("### Actions")
    if st.button("Optimize Resume"):
        if st.session_state.resume_text and st.session_state.job_description:
            st.session_state.optimized_resume = optimize_resume(
                st.session_state.resume_text,
                st.session_state.job_description
            )
            st.success("Resume optimized!")
    
    if st.button("Generate Cover Letter"):
        if st.session_state.resume_text and st.session_state.job_description:
            st.session_state.cover_letter = generate_cover_letter(
                st.session_state.resume_text,
                st.session_state.job_description
            )
            st.success("Cover letter generated!")
    
    if st.button("Optimize LinkedIn"):
        if st.session_state.resume_text:
            st.session_state.linkedin_profile = optimize_linkedin(
                st.session_state.resume_text
            )
            st.success("LinkedIn profile optimized!")
    
    st.markdown("### Version History")
    for i, version in enumerate(st.session_state.version_history):
        st.write(f"**Version {i+1}:** {version['score']} - {version['timestamp']}")
    
    if st.button("Clear All"):
        st.session_state.resume_text = ""
        st.session_state.job_description = ""
        st.session_state.optimized_resume = ""
        st.session_state.cover_letter = ""
        st.session_state.linkedin_profile = ""
        st.session_state.version_history = []

# Main Content
st.title("📄 Resume Optimizer AI")

# Display resume if uploaded
if st.session_state.resume_text:
    st.subheader("Your Resume")
    st.text(st.session_state.resume_text)
    
    # Display optimized resume
    if st.session_state.optimized_resume:
        st.subheader("Optimized Resume")
        st.text(st.session_state.optimized_resume)
        
        # Download button
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Download Optimized Resume"):
                download_resume(st.session_state.optimized_resume)
        
        with col2:
            if st.button("Download Cover Letter"):
                download_cover_letter(st.session_state.cover_letter)

# Display LinkedIn profile
if st.session_state.linkedin_profile:
    st.subheader("Optimized LinkedIn Profile")
    st.text(st.session_state.linkedin_profile)

# Display cover letter
if st.session_state.cover_letter:
    st.subheader("Generated Cover Letter")
    st.text(st.session_state.cover_letter)

# Display ATS score
if st.session_state.job_description and st.session_state.resume_text:
    score = calculate_ats_score(
        st.session_state.resume_text,
        st.session_state.job_description
    )
    st.metric("ATS Score", f"{score['score']}/100")
    st.write(f"**Keywords Matched:** {score['matched_keywords']}")
    st.write(f"**Missing Keywords:** {score['missing_keywords']}")