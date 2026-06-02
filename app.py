import streamlit as st
import pandas as pd
import re
import pdfplumber

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="AI Resume Screening Dashboard",
    layout="wide"
)

st.title("🤖 AI Resume Screening Dashboard")

st.write(
    "Upload Job Description and Candidate Resumes"
)


# ==================================================
# SKILLS DATABASE
# ==================================================

skills_db = [
    "python",
    "react",
    "sql",
    "machine learning",
    "ml",
    "java",
    "spring boot",
    "tensorflow",
    "pytorch",
    "javascript",
    "aws",
    "docker",
    "kubernetes",
    "html",
    "css",
    "flask",
    "django",
    "fastapi",
    "pandas",
    "numpy",
    "langchain",
    "genai",
    "llm",
    "power bi",
    "excel"
]


# ==================================================
# SYNONYM MAPPING
# ==================================================

synonyms = {
    "ml": "machine learning",
    "js": "javascript",
    "gen ai": "genai",
    "ai": "machine learning"
}


# ==================================================
# CLEAN TEXT
# ==================================================

def clean_text(text):

    text = text.lower()

    text = re.sub(r'[^a-zA-Z0-9 ]', '', text)

    return text


# ==================================================
# EXTRACT SKILLS
# ==================================================

def extract_skills(text):

    text = clean_text(text)

    found_skills = []

    # CHECK SKILLS
    for skill in skills_db:

        if skill.lower() in text:
            found_skills.append(skill.lower())

    # HANDLE SYNONYMS
    normalized_skills = []

    for skill in found_skills:

        if skill in synonyms:
            normalized_skills.append(
                synonyms[skill]
            )

        else:
            normalized_skills.append(skill)

    return list(set(normalized_skills))


# ==================================================
# PDF TEXT EXTRACTION
# ==================================================

def extract_text_from_pdf(pdf_file):

    text = ""

    with pdfplumber.open(pdf_file) as pdf:

        for page in pdf.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text

    return text


# ==================================================
# JOB DESCRIPTION INPUT
# ==================================================

st.header("📄 Job Description")

job_description = st.text_area(
    "Enter Job Description",
    height=200
)


# ==================================================
# RESUME UPLOAD
# ==================================================

st.header("📂 Upload Candidate Resumes")

uploaded_files = st.file_uploader(
    "Upload Resume PDFs",
    type=["pdf"],
    accept_multiple_files=True
)


# ==================================================
# PROCESS BUTTON
# ==================================================

if st.button("🚀 Rank Candidates"):

    # VALIDATION
    if not job_description:

        st.warning(
            "Please enter job description"
        )

    elif not uploaded_files:

        st.warning(
            "Please upload resumes"
        )

    else:

        # ==========================================
        # EXTRACT JD SKILLS
        # ==========================================

        jd_skills = extract_skills(
            job_description
        )

        st.subheader("🧠 Job Description Skills")

        st.write(jd_skills)

        # ==========================================
        # PROCESS RESUMES
        # ==========================================

        candidate_data = []

        resume_texts = []

        candidate_names = []

        for file in uploaded_files:

            resume_text = extract_text_from_pdf(file)

            resume_texts.append(resume_text)

            candidate_names.append(file.name)

        # ==========================================
        # TF-IDF MODEL
        # ==========================================

        documents = [job_description] + resume_texts

        vectorizer = TfidfVectorizer()

        tfidf_matrix = vectorizer.fit_transform(
            documents
        )

        similarity_scores = cosine_similarity(
            tfidf_matrix[0:1],
            tfidf_matrix[1:]
        )[0]

        # ==========================================
        # PROCESS EACH CANDIDATE
        # ==========================================

        for i in range(len(resume_texts)):

            candidate_skills = extract_skills(
                resume_texts[i]
            )

            matched_skills = list(
                set(jd_skills).intersection(
                    candidate_skills
                )
            )

            missing_skills = list(
                set(jd_skills) - set(candidate_skills)
            )

            score = round(
                similarity_scores[i] * 100,
                2
            )

            # EXPERIENCE LEVEL
            if score >= 70:
                recommendation = "Highly Recommended"

            elif score >= 40:
                recommendation = "Recommended"

            else:
                recommendation = "Not Recommended"

            candidate_data.append({

                "Candidate Name":
                    candidate_names[i],

                "Match Score":
                    score,

                "Matched Skills":
                    ", ".join(matched_skills),

                "Missing Skills":
                    ", ".join(missing_skills),

                "Recommendation":
                    recommendation
            })

        # ==========================================
        # SORT RESULTS
        # ==========================================

        candidate_data = sorted(
            candidate_data,
            key=lambda x: x["Match Score"],
            reverse=True
        )

        # ==========================================
        # DISPLAY TABLE
        # ==========================================

        st.header("📊 Candidate Rankings")

        df = pd.DataFrame(candidate_data)

        st.dataframe(
            df,
            use_container_width=True
        )

        # ==========================================
        # BEST CANDIDATE
        # ==========================================

        best_candidate = candidate_data[0]

        st.success(
            f"🏆 Best Candidate: "
            f"{best_candidate['Candidate Name']}"
        )

        # ==========================================
        # CANDIDATE CARDS
        # ==========================================

        st.header("📋 Detailed Candidate Analysis")

        for candidate in candidate_data:

            st.markdown("---")

            st.subheader(
                f"👤 {candidate['Candidate Name']}"
            )

            st.write(
                f"### 📈 Match Score: "
                f"{candidate['Match Score']}%"
            )

            st.write(
                f"✅ Matched Skills: "
                f"{candidate['Matched Skills']}"
            )

            st.write(
                f"❌ Missing Skills: "
                f"{candidate['Missing Skills']}"
            )

            st.write(
                f"🎯 Recommendation: "
                f"{candidate['Recommendation']}"
            )

        # ==========================================
        # DOWNLOAD CSV
        # ==========================================

        csv = df.to_csv(index=False)

        st.download_button(
            label="📥 Download Results CSV",
            data=csv,
            file_name="candidate_rankings.csv",
            mime="text/csv"
        )
