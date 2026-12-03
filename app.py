"""Streamlit interface for the resume classification prototype."""

from pathlib import Path

import joblib
import streamlit as st

from preprocessing import NLPPreprocessor
from ranking import ResumeRanker


st.set_page_config(page_title="Resume Classification and Ranking", layout="wide")
st.title("Resume Classification and Ranking")

model_path = Path("models/classification_model.pkl")
vectorizer_path = Path("models/vectorizer.pkl")
if not model_path.exists() or not vectorizer_path.exists():
    st.error(
        "Model artifacts are missing. Run classification.py after placing "
        "data/Resume_Data.csv in the expected location."
    )
    st.stop()

classifier = joblib.load(model_path)
ranker = ResumeRanker()
preprocessor = NLPPreprocessor()

uploaded_files = st.file_uploader(
    "Upload resumes (TXT files)", type=["txt"], accept_multiple_files=True
)
job_description = st.text_area("Job description")

if st.button("Classify and rank", type="primary"):
    if not uploaded_files:
        st.warning("Upload at least one resume.")
        st.stop()
    if not job_description.strip():
        st.warning("Enter a job description.")
        st.stop()

    resume_texts = [
        preprocessor.preprocess_text(file.getvalue().decode("utf-8", errors="replace"))
        for file in uploaded_files
    ]
    processed_job = preprocessor.preprocess_text(job_description)

    predictions = classifier.predict(ranker.vectorizer.transform(resume_texts))
    ranked_indices = ranker.rank_resumes(processed_job, resume_texts)

    st.subheader("Classification results")
    for index, prediction in enumerate(predictions):
        st.write(f"{uploaded_files[index].name}: **{prediction}**")

    st.subheader("Ranked resumes")
    for position, index in enumerate(ranked_indices, start=1):
        st.write(f"{position}. {uploaded_files[index].name}")
