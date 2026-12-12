import streamlit as st
import os

from modules.resume_screener.resume_analyzer import analyze_resume_file
from utils.file_handler import save_resume, delete_uploaded_file


st.title("Resume Screener")

st.write(
    "Upload a resume and provide a job description to evaluate "
    "the candidate's skills and suitability for the role."
)

uploaded_resume = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx"]
)

job_description = st.text_area(
    "Paste Job Description",
    height=250,
    placeholder="Paste the complete job description here..."
)

if uploaded_resume is not None:
    st.write(f"Uploaded Resume: {uploaded_resume.name}")

if st.button("Analyze Resume", type="primary"):
    if uploaded_resume is None:
        st.error("Please upload a resume.")
    elif not job_description.strip():
        st.error("Please provide a job description.")
    else:
        file_path = None

        try:
            with st.spinner("Analyzing resume....."):
                file_path = save_resume(uploaded_resume)

                result = analyze_resume_file(
                    file_path=file_path,
                    job_description=job_description
                )

            st.subheader("Resume Analysis")

            st.write(result["ai_analysis"])

            st.divider()

            st.subheader("Skill Match Analysis")

            comparison = result["skill_comparison"]

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Skill Match",
                f"{comparison['match_percentage']}%"
            )

            col2.metric(
                "Matched Skills",
                len(comparison["matched_skills"])
            )

            col3.metric(
                "Missing Skills",
                len(comparison["missing_skills"])
            )

            st.progress(
                comparison["match_percentage"] / 100
            )

            st.subheader("Matched Skills")

            if comparison["matched_skills"]:
                st.write(", ".join(comparison["matched_skills"]))
            else:
                st.info("No matching skills were identified.")

            st.subheader("Missing Skills")

            if comparison["missing_skills"]:
                st.write(", ".join(comparison["missing_skills"]))
            else:
                st.success("No missing skills were identified.")

            st.subheader("Resume Skills by Category")

            for category, skills in result["resume_skills"].items():
                with st.expander(category):
                    st.write(", ".join(skills))

            report = f"""
RESUME SCREENING REPORT

AI ANALYSIS
{result['ai_analysis']}

SKILL MATCH: {comparison['match_percentage']}%

MATCHED SKILLS
{', '.join(comparison['matched_skills'])}

MISSING SKILLS
{', '.join(comparison['missing_skills'])}
"""

            st.download_button(
                label="Download Analysis Report",
                data=report,
                file_name="resume_analysis_report.txt",
                mime="text/plain"
            )

        except Exception as error:
            st.error(f"Unable to analyze resume: {error}")

        finally:
            if file_path and os.path.exists(file_path):
                delete_uploaded_file(file_path)
