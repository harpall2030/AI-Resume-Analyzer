
import streamlit as st

from analyzer import (
    extract_pdf_text,
    analyze_resume
)

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("AI Resume Analyzer")
st.caption("NLP-powered Resume and Job Matching")

st.info(
    "Upload a resume and enter a job description "
    "to identify matching skills and skill gaps."
)

col1, col2 = st.columns(2)

with col1:
    resume = st.file_uploader(
        "Upload Resume",
        type=["pdf"]
    )

with col2:
    job_description = st.text_area(
        "Job Description",
        height=200
    )

if st.button(
    "Analyze Resume",
    type="primary",
    use_container_width=True
):

    if resume is None:
        st.warning("Please upload a resume.")

    elif not job_description.strip():
        st.warning("Please enter a job description.")

    else:
        try:
            with st.spinner("Analyzing resume..."):

                resume_text = extract_pdf_text(resume)

                if not resume_text.strip():
                    st.warning(
                        "No readable text found."
                    )
                    st.stop()

                result = analyze_resume(
                    resume_text,
                    job_description
                )

            st.success("Analysis completed!")

            st.subheader("Analysis Results")

            score = result["skill_score"]

            m1, m2, m3 = st.columns(3)

            m1.metric(
                "Skill Match",
                f"{score}%" if score is not None
                else "N/A"
            )

            m2.metric(
                "Text Similarity",
                f'{result["similarity_score"]}%'
            )

            m3.metric(
                "Missing Skills",
                len(result["missing_skills"])
            )

            if score is not None:
                st.progress(score / 100)
            else:
                st.info(
                    "No known skills detected "
                    "in the job description."
                )

            left, right = st.columns(2)

            with left:
                st.subheader("Matched Skills")

                for skill in result["matched_skills"]:
                    st.success(skill)

                if not result["matched_skills"]:
                    st.write("No matching skills found.")

            with right:
                st.subheader("Missing Skills")

                for skill in result["missing_skills"]:
                    st.warning(skill)

                if not result["missing_skills"]:
                    st.write("No missing known skills.")

            st.subheader("Recommendations")

            for skill in result["missing_skills"]:
                st.write(
                    f"- Learn or improve {skill}."
                )

            with st.expander("Extracted Resume Text"):
                st.text(resume_text)

            st.caption(
                "Scores are approximate text and skill "
                "comparisons, not hiring predictions."
            )

        except Exception as error:
            st.error(f"Analysis failed: {error}")