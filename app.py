# ==========================================
# app.py
# BERT Powered CV Screening UI
# ==========================================

import streamlit as st
from util import (
    extract_text_from_pdf,
    clean_skills,
    match_skills,
    calculate_similarity,
    check_eligibility
)

st.set_page_config(page_title="BERT CV Screening", layout="wide")
st.title("🤖 AI CV Screening using BERT")

st.subheader("📝 Enter Job Requirements (comma separated)")
job_input = st.text_area(
    "Example: Python, Machine Learning, SQL, Deep Learning",
    height=120
)

st.subheader("📤 Upload Candidate CV (PDF)")
uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

if st.button("🔍 Analyze CV"):

    if uploaded_file is None or job_input.strip() == "":
        st.warning("⚠ Please upload CV and enter job requirements.")

    else:
        # Extract CV Text
        cv_text = extract_text_from_pdf(uploaded_file)

        # Clean Skills
        job_requirements = clean_skills(job_input)

        # BERT Similarity
        similarity_score = calculate_similarity(job_input, cv_text)

        # Skill Matching
        matched, not_matched, match_percentage = match_skills(
            cv_text, job_requirements
        )

        # Eligibility
        eligibility = check_eligibility(match_percentage)

        # -----------------------------------------
        # Display Results
        # -----------------------------------------
        st.markdown("---")
        st.subheader("📊 BERT Analysis Result")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Semantic Similarity Score", round(similarity_score, 3))
            st.metric("Match Percentage", f"{round(match_percentage*100,2)}%")

        with col2:
            st.metric("Eligibility Status", eligibility)

        st.markdown("---")

        # Skill Details
        st.subheader("📌 Requirement Matching Details")

        col3, col4 = st.columns(2)

        with col3:
            st.success(f"Matched Skills ({len(matched)})")
            for skill in matched:
                st.write("✅", skill)

        with col4:
            st.error(f"Not Matched Skills ({len(not_matched)})")
            for skill in not_matched:
                st.write("❌", skill)

        st.markdown("---")

        st.subheader("🏆 Ranking Summary")

        st.table({
            "Candidate Name": [uploaded_file.name],
            "Similarity Score": [round(similarity_score, 3)],
            "Match %": [round(match_percentage*100,2)],
            "Eligibility": [eligibility]
        })