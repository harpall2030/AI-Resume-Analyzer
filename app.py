
import csv
import io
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


def generate_report(result):

    output = io.StringIO()

    writer = csv.writer(output)

    writer.writerow(["Metric", "Result"])

    writer.writerow([
        "Skill Match (%)",
        result["skill_score"]
    ])

    writer.writerow([
        "Text Similarity (%)",
        result["similarity_score"]
    ])

    writer.writerow([
        "Matched Skills",
        ", ".join(result["matched_skills"])
    ])

    writer.writerow([
        "Missing Skills",
        ", ".join(result["missing_skills"])
    ])

    return output.getvalue()


st.title("AI Resume Analyzer")

st.caption(
    "NLP-powered job matching and skill gap analysis"
)


with st.sidebar:

    st.header("About")

    st.write(
        "Compare your resume with a job "
        "description using statistical NLP."
    )

    st.subheader("Technologies")

    st.markdown("""
    - Python
    - Streamlit
    - PyMuPDF
    - Scikit-learn
    - TF-IDF
    - Cosine Similarity
    """)

    st.info(
        "This is an educational tool, "
        "not a hiring prediction system."
    )


with st.form("resume_form"):

    col1, col2 = st.columns(2)

    with col1:

        resume = st.file_uploader(
            "Upload Resume",
            type=["pdf"]
        )

    with col2:

        job_description = st.text_area(
            "Enter Job Description",
            height=200
        )

    submitted = st.form_submit_button(
        "Analyze Resume",
        type="primary"
    )


if "result" not in st.session_state:
    st.session_state.result = None


if submitted:

    st.session_state.result = None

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
                        "No readable text found in PDF."
                    )

                else:

                    st.session_state.result = (
                        analyze_resume(
                            resume_text,
                            job_description
                        )
                    )

        except Exception:

            st.error(
                "Unable to analyze the resume. "
                "Please check your PDF file."
            )


result = st.session_state.result


if result is not None:

    st.success("Analysis completed!")

    st.caption("Results from your last submitted analysis.")

    st.subheader("Analysis Overview")

    skill_score = result["skill_score"]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Skill Match",
        f"{skill_score}%"
        if skill_score is not None
        else "N/A"
    )

    col2.metric(
        "Text Similarity",
        f'{result["similarity_score"]}%'
    )

    col3.metric(
        "Missing Skills",
        len(result["missing_skills"])
    )

    if skill_score is None:

        st.info(
            "No recognized skills found "
            "in the job description."
        )

    st.divider()

    left, right = st.columns(2)

    with left:

        st.subheader("Matched Skills")

        for skill in result["matched_skills"]:
            st.success(skill)

        if not result["matched_skills"]:
            st.write("No recognized matching skills.")

    with right:

        st.subheader("Missing Skills")

        for skill in result["missing_skills"]:
            st.warning(skill)

        if not result["missing_skills"]:
            st.write("No missing recognized skills.")

    st.divider()

    st.subheader("Learning Recommendations")

    for skill in result["missing_skills"]:
        st.write(
            f"- Practice {skill} through "
            "a hands-on project."
        )

    if not result["missing_skills"]:
        st.write(
            "Review the full job description "
            "for requirements beyond our skill list."
        )

    st.download_button(
        label="Download Analysis Report",
        data=generate_report(result),
        file_name="resume_analysis.csv",
        mime="text/csv"
    )

    st.caption(
        "Keyword matching does not verify actual "
        "skills, experience or suitability for a job."
    )
