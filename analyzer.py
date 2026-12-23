
import re
import pymupdf

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from skills import SKILLS, SKILL_ALIASES


def extract_pdf_text(pdf_file):
    pdf_file.seek(0)

    with pymupdf.open(
        stream=pdf_file.read(),
        filetype="pdf"
    ) as document:
        return "\n".join(
            page.get_text() for page in document
        )



def extract_skills(text):

    found_skills = set()

    text = re.sub(r"\s+", " ", text)

    for skill in SKILLS:

        aliases = SKILL_ALIASES.get(skill, [])

        variations = [skill] + aliases

        for variation in variations:

            pattern = (
                r"(?<!\w)"
                + re.escape(variation)
                + r"(?!\w)"
            )

            if re.search(
                pattern,
                text,
                re.IGNORECASE
            ):
                found_skills.add(skill)
                break

    return found_skills


def calculate_similarity(resume_text, job_description):
    vectorizer = TfidfVectorizer(
        stop_words="english"
    )

    try:
        vectors = vectorizer.fit_transform([
            resume_text,
            job_description
        ])

        similarity = cosine_similarity(
            vectors[0:1],
            vectors[1:2]
        )[0][0]

        return round(float(similarity) * 100, 2)

    except ValueError:
        return 0.0


def analyze_resume(resume_text, job_description):

    resume_skills = extract_skills(resume_text)

    required_skills = extract_skills(
        job_description
    )

    matched_skills = (
        resume_skills & required_skills
    )

    missing_skills = (
        required_skills - resume_skills
    )

    if required_skills:
        skill_score = round(
            len(matched_skills)
            / len(required_skills) * 100,
            2
        )
    else:
        skill_score = None

    similarity_score = calculate_similarity(
        resume_text,
        job_description
    )

    return {
        "resume_skills": sorted(resume_skills),
        "required_skills": sorted(required_skills),
        "matched_skills": sorted(matched_skills),
        "missing_skills": sorted(missing_skills),
        "skill_score": skill_score,
        "similarity_score": similarity_score
    }