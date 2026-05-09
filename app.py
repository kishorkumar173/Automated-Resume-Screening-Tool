import streamlit as st
import pandas as pd
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from PyPDF2 import PdfReader
from docx import Document

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="Automated Resume Screening Tool",
    page_icon="📄",
    layout="wide"
)

# =========================
# PROFESSIONAL CSS
# =========================

st.markdown("""
<style>

/* MAIN APP */

.stApp {
    background-color: #0f172a;
    color: white;
    font-family: sans-serif;
}

/* HIDE STREAMLIT */

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header {
    visibility: hidden;
}

/* TITLE */

.title {
    font-size: 42px;
    font-weight: 800;
    color: #f8fafc;
    margin-bottom: 10px;
}

.subtitle {
    font-size: 17px;
    color: #94a3b8;
    margin-bottom: 30px;
}

/* METRIC CARDS */

.metric-card {
    background: #1e293b;
    padding: 28px;
    border-radius: 18px;
    border: 1px solid #334155;
    box-shadow: 0px 4px 20px rgba(0,0,0,0.25);
    transition: 0.3s;
}

.metric-card:hover {
    transform: translateY(-5px);
    border: 1px solid #3b82f6;
}

.metric-title {
    font-size: 16px;
    color: #94a3b8;
    margin-bottom: 12px;
}

.metric-value {
    font-size: 34px;
    font-weight: bold;
    color: white;
}

/* TEXT AREA */

textarea {
    background-color: #1e293b !important;
    color: white !important;
    border-radius: 16px !important;
    border: 1px solid #334155 !important;
    padding: 15px !important;
    font-size: 16px !important;
}

textarea:focus {
    border: 1px solid #3b82f6 !important;
    box-shadow: none !important;
}

/* FILE UPLOADER */

[data-testid="stFileUploader"] {
    background: #1e293b;
    padding: 20px;
    border-radius: 16px;
    border: 1px solid #334155;
}

/* BUTTON */

.stButton > button {

    width: 100%;
    height: 52px;

    border-radius: 14px;

    border: none;

    background: linear-gradient(
        90deg,
        #2563eb,
        #3b82f6
    );

    color: white;

    font-size: 18px;
    font-weight: 600;

    transition: 0.3s;
}

.stButton > button:hover {

    transform: translateY(-2px);

    background: linear-gradient(
        90deg,
        #1d4ed8,
        #2563eb
    );
}

/* DATAFRAME */

[data-testid="stDataFrame"] {

    border-radius: 16px;

    overflow: hidden;

    border: 1px solid #334155;
}

/* SUCCESS */

.stSuccess {

    background-color: #064e3b !important;

    color: #d1fae5 !important;

    border-radius: 14px;
}

/* WARNING */

.stWarning {

    border-radius: 14px;
}

/* SCROLLBAR */

::-webkit-scrollbar {
    width: 10px;
}

::-webkit-scrollbar-track {
    background: #0f172a;
}

::-webkit-scrollbar-thumb {
    background: #334155;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# =========================
# HEADER
# =========================

st.markdown(
    '<div class="title">📄 Automated Resume Screening Tool</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI-Powered ATS Dashboard using Python, NLP, TF-IDF & Cosine Similarity</div>',
    unsafe_allow_html=True
)

# =========================
# TEXT EXTRACTION FUNCTIONS
# =========================

def extract_text_from_pdf(pdf_file):

    text = ""

    try:

        reader = PdfReader(pdf_file)

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text + " "

    except Exception:

        st.error(f"❌ Error reading PDF file: {pdf_file.name}")

    return text


def extract_text_from_docx(docx_file):

    text = ""

    try:

        doc = Document(docx_file)

        for para in doc.paragraphs:

            text += para.text + " "

    except Exception:

        st.error(
            f"❌ Cannot read file: {docx_file.name}. "
            "Please upload only valid .docx files."
        )

    return text

# =========================
# CLEAN TEXT
# =========================

def clean_text(text):

    text = text.lower()

    text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)

    text = re.sub(r'\s+', ' ', text)

    return text.strip()

# =========================
# DEFAULT METRIC CARDS
# =========================

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.markdown("""
    <div class="metric-card">
        <div class="metric-title">📄 Total Resumes</div>
        <div class="metric-value">0</div>
    </div>
    """, unsafe_allow_html=True)

with col2:

    st.markdown("""
    <div class="metric-card">
        <div class="metric-title">✅ Shortlisted</div>
        <div class="metric-value">0</div>
    </div>
    """, unsafe_allow_html=True)

with col3:

    st.markdown("""
    <div class="metric-card">
        <div class="metric-title">❌ Rejected</div>
        <div class="metric-value">0</div>
    </div>
    """, unsafe_allow_html=True)

with col4:

    st.markdown("""
    <div class="metric-card">
        <div class="metric-title">📈 Average Match</div>
        <div class="metric-value">0%</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# =========================
# JOB DESCRIPTION
# =========================

job_description = st.text_area(
    "📌 Paste Job Description",
    height=220,
    placeholder="Enter job description here..."
)

# =========================
# FILE UPLOAD
# =========================

uploaded_files = st.file_uploader(
    "📂 Upload Resumes (PDF/DOCX)",
    type=["pdf", "docx"],
    accept_multiple_files=True
)

# =========================
# ANALYZE BUTTON
# =========================

if st.button("🚀 Analyze Resumes"):

    with st.spinner("Analyzing resumes using AI & NLP..."):

        if not job_description:

            st.warning("Please enter job description.")

        elif not uploaded_files:

            st.warning("Please upload resumes.")

        else:

            resume_data = []

            cleaned_jd = clean_text(job_description)

            # =========================
            # PROCESS RESUMES
            # =========================

            for file in uploaded_files:

                text = ""

                if file.name.endswith(".pdf"):

                    text = extract_text_from_pdf(file)

                elif file.name.endswith(".docx"):

                    text = extract_text_from_docx(file)

                cleaned_resume = clean_text(text)

                resume_data.append({
                    "Resume": file.name,
                    "Text": cleaned_resume
                })

            # =========================
            # TF-IDF
            # =========================

            documents = [cleaned_jd]

            for resume in resume_data:

                documents.append(resume["Text"])

            vectorizer = TfidfVectorizer()

            tfidf_matrix = vectorizer.fit_transform(documents)

            # =========================
            # COSINE SIMILARITY
            # =========================

            job_vector = tfidf_matrix[0]

            resume_vectors = tfidf_matrix[1:]

            scores = cosine_similarity(
                job_vector,
                resume_vectors
            )

            # =========================
            # RESULTS
            # =========================

            results = []

            shortlisted_count = 0

            total_score = 0

            for i, resume in enumerate(resume_data):

                score = round(scores[0][i] * 100, 2)

                total_score += score

                decision = (
                    "Shortlisted"
                    if score >= 15
                    else "Rejected"
                )

                if decision == "Shortlisted":
                    shortlisted_count += 1

                results.append({
                    "Resume": resume["Resume"],
                    "Score": score,
                    "Decision": decision
                })

            rejected_count = len(results) - shortlisted_count

            average_score = round(
                total_score / len(results),
                2
            )

            # =========================
            # DATAFRAME
            # =========================

            df = pd.DataFrame(results)

            df = df.sort_values(
                by="Score",
                ascending=False
            )

            # =========================
            # UPDATED METRIC CARDS
            # =========================

            st.markdown("<br>", unsafe_allow_html=True)

            col1, col2, col3, col4 = st.columns(4)

            with col1:

                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-title">📄 Total Resumes</div>
                    <div class="metric-value">{len(df)}</div>
                </div>
                """, unsafe_allow_html=True)

            with col2:

                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-title">✅ Shortlisted</div>
                    <div class="metric-value">{shortlisted_count}</div>
                </div>
                """, unsafe_allow_html=True)

            with col3:

                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-title">❌ Rejected</div>
                    <div class="metric-value">{rejected_count}</div>
                </div>
                """, unsafe_allow_html=True)

            with col4:

                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-title">📈 Average Match</div>
                    <div class="metric-value">{average_score}%</div>
                </div>
                """, unsafe_allow_html=True)

            # =========================
            # RESULTS SECTION
            # =========================

            st.markdown("<br>", unsafe_allow_html=True)

            st.markdown("""
            <h3 style='color:white;'>
            📊 Candidate Ranking Dashboard
            </h3>
            """, unsafe_allow_html=True)

            st.dataframe(
                df,
                use_container_width=True
            )

            # =========================
            # TOP CANDIDATE
            # =========================

            top_candidate = df.iloc[0]

            st.success(
                f"🏆 Top Candidate: {top_candidate['Resume']} "
                f"with {top_candidate['Score']}% match"
            )

            # =========================
            # DOWNLOAD REPORT
            # =========================

            csv = df.to_csv(index=False)

            st.download_button(
                label="⬇ Download CSV Report",
                data=csv,
                file_name="resume_report.csv",
                mime="text/csv"
            )