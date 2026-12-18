
import streamlit as st
import pandas as pd
import pdfplumber
import re
import nltk

from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download('stopwords', quiet=True)
stop_words = set(stopwords.words('english'))

st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Screening System")
st.write("Upload resumes and compare them with a job description.")

# Text cleaning function
def clean_text(text):
    text = text.lower()
    text = re.sub(r'\S+@\S+', ' ', text)
    text = re.sub(r'https?://\S+|www\.\S+', ' ', text)
    text = re.sub(r'\d+', ' ', text)
    text = re.sub(r'[^a-zA-Z\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()

    words = text.split()
    words = [word for word in words if word not in stop_words]

    return ' '.join(words)

# Required skills
required_skills = [
    "python", "sql", "excel", "power bi", "tableau",
    "pandas", "numpy", "matplotlib", "statistics",
    "data cleaning", "data analysis", "data visualization",
    "exploratory data analysis", "reporting", "communication"
]

# Input job description
st.subheader("1. Enter Job Description")

job_description = st.text_area(
    "Paste the job description here:",
    height=180
)

# Upload resumes
st.subheader("2. Upload Candidate Resumes")

uploaded_files = st.file_uploader(
    "Upload PDF resumes",
    type=["pdf"],
    accept_multiple_files=True
)

# Process button
if st.button("Screen Resumes"):

    if not job_description.strip():
        st.warning("Please enter a job description.")

    elif not uploaded_files:
        st.warning("Please upload at least one PDF resume.")

    else:
        resume_names = []
        resume_texts = []

        # Extract text from PDF files
        for file in uploaded_files:
            text = ""

            with pdfplumber.open(file) as pdf:
                for page in pdf.pages:
                    text += page.extract_text() or ""

            if text.strip():
                resume_names.append(file.name)
                resume_texts.append(clean_text(text))

        if not resume_texts:
            st.error("No readable text found in the uploaded PDFs.")

        else:
            cleaned_jd = clean_text(job_description)

            # TF-IDF vectorization
            documents = resume_texts + [cleaned_jd]

            tfidf = TfidfVectorizer()
            tfidf_matrix = tfidf.fit_transform(documents)

            # Calculate similarity
            similarity = cosine_similarity(
                tfidf_matrix[:-1],
                tfidf_matrix[-1]
            ).flatten() * 100

            # Extract matching skills
            results = []

            for i, text in enumerate(resume_texts):

                matched_skills = []

                for skill in required_skills:
                    pattern = r'\b' + re.escape(skill) + r'\b'

                    if re.search(pattern, text):
                        matched_skills.append(skill)

                skill_percentage = (
                    len(matched_skills) / len(required_skills)
                ) * 100

                combined_score = (
                    similarity[i] * 0.50 +
                    skill_percentage * 0.50
                )

                results.append({
                    "Resume": resume_names[i],
                    "TF-IDF Score (%)": round(similarity[i], 2),
                    "Matched Skills": ", ".join(matched_skills),
                    "Skill Score (%)": round(skill_percentage, 2),
                    "Combined Score (%)": round(combined_score, 2)
                })

            results_df = pd.DataFrame(results)

            results_df = results_df.sort_values(
                by="Combined Score (%)",
                ascending=False
            ).reset_index(drop=True)

            results_df.insert(
                0,
                "Rank",
                range(1, len(results_df) + 1)
            )

            st.success("Resume screening completed!")

            # Display metrics
            col1, col2, col3 = st.columns(3)

            col1.metric("Resumes Processed", len(results_df))
            col2.metric(
                "Highest Combined Score",
                f"{results_df['Combined Score (%)'].max()}%"
            )
            col3.metric(
                "Required Skills",
                len(required_skills)
            )

            # Display ranking table
            st.subheader("3. Candidate Ranking")
            st.dataframe(results_df, use_container_width=True)

            # Display chart
            st.subheader("4. Candidate Matching Scores")

            chart_data = results_df.set_index("Resume")[
                ["Combined Score (%)"]
            ]

            st.bar_chart(chart_data)

            # Download results
            csv = results_df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="Download Candidate Results",
                data=csv,
                file_name="candidate_screening_results.csv",
                mime="text/csv"
            )

            st.info(
                "This application provides preliminary text-based "
                "matching. Scores are not hiring probabilities or "
                "automatic hiring decisions. Review candidates manually."
            )
