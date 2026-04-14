import streamlit as st

def download_resume(text):
    st.download_button(
        label="Download Optimized Resume",
        data=text,
        file_name="optimized_resume.txt",
        mime="text/plain"
    )

def download_cover_letter(text):
    st.download_button(
        label="Download Cover Letter",
        data=text,
        file_name="cover_letter.txt",
        mime="text/plain"
    )