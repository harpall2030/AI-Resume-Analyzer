
# AI Resume Analyzer

An NLP-based application that compares PDF resumes
with job descriptions to identify matching skills,
skill gaps, and textual similarity.

## Features

- PDF resume text extraction
- Technical skill extraction
- Skill synonym normalization
- TF-IDF vectorization
- Cosine similarity analysis
- Skill gap recommendations
- Interactive Streamlit dashboard
- Downloadable CSV reports
- Automated unit tests

## Technology Stack

- Python
- Streamlit
- PyMuPDF
- Scikit-learn
- Regular expressions
- Unittest

## Architecture

Resume PDF + Job Description
    |
Text Extraction and Skill Extraction
    |
TF-IDF and Cosine Similarity
    |
Skill Gap Analysis
    |
Streamlit Dashboard and CSV Report

## Installation

Clone this repository and open the project folder.

Create a virtual environment:

    python -m venv .venv

Activate it on Windows PowerShell:

    .\.venv\Scripts\Activate.ps1

Install dependencies:

    python -m pip install -r requirements.txt

## Run the Application

    python -m streamlit run app.py

## Run Tests

    python -m unittest -v

## Screenshots

![Dashboard](screenshots/dashboard.png)

## Limitations

- Uses a predefined technical skills dictionary.
- Does not fully understand context or skill proficiency.
- Does not support scanned PDFs without OCR.
- Similarity scores are not hiring predictions.
- Does not use a trained classification model or LLM.

## Future Improvements

- Semantic search using embeddings
- OCR for scanned resumes
- Additional skill categories
- Structured experience extraction
- Improved skill normalization

## Privacy

Use synthetic or redacted resumes for public demos.
Do not upload personal resumes to the repository.

## Purpose

Built as a portfolio project to demonstrate Python,
statistical NLP, application development and testing.
