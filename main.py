import os
import re
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from PyPDF2 import PdfReader
from docx import Document

# =========================
# TEXT EXTRACTION FUNCTIONS
# =========================

def extract_text_from_pdf(pdf_path):
    text = ""

    try:
        reader = PdfReader(pdf_path)

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text + " "

    except Exception as e:
        print(f"Error reading PDF {pdf_path}: {e}")

    return text


def extract_text_from_docx(docx_path):
    text = ""

    try:
        doc = Document(docx_path)

        for para in doc.paragraphs:
            text += para.text + " "

    except Exception as e:
        print(f"Error reading DOCX {docx_path}: {e}")

    return text


# =========================
# TEXT CLEANING
# =========================

def clean_text(text):

    text = text.lower()

    text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)

    text = re.sub(r'\s+', ' ', text)

    return text.strip()


# =========================
# LOAD JOB DESCRIPTION
# =========================

with open("data/job_description.txt", "r", encoding="utf-8") as file:
    job_description = file.read()

job_description = clean_text(job_description)

print("\n===== JOB DESCRIPTION =====\n")
print(job_description[:500])

# =========================
# READ RESUMES
# =========================

resume_folder = "resumes"

resume_data = []

for file_name in os.listdir(resume_folder):

    file_path = os.path.join(resume_folder, file_name)

    text = ""

    # PDF Extraction
    if file_name.endswith(".pdf"):
        text = extract_text_from_pdf(file_path)

    # DOCX Extraction
    elif file_name.endswith(".docx"):
        text = extract_text_from_docx(file_path)

    cleaned_text = clean_text(text)

    # DEBUG OUTPUT
    print("\n==============================")
    print(f"Resume File: {file_name}")
    print("==============================")
    print(cleaned_text[:500])

    resume_data.append({
        "Resume": file_name,
        "Text": cleaned_text
    })

# =========================
# TF-IDF VECTORIZATION
# =========================

documents = [job_description]

for resume in resume_data:
    documents.append(resume["Text"])

vectorizer = TfidfVectorizer()

tfidf_matrix = vectorizer.fit_transform(documents)

# =========================
# COSINE SIMILARITY
# =========================

job_vector = tfidf_matrix[0]

resume_vectors = tfidf_matrix[1:]

scores = cosine_similarity(job_vector, resume_vectors)

# =========================
# GENERATE SCORES
# =========================

results = []

for i, resume in enumerate(resume_data):

    score = round(scores[0][i] * 100, 2)

    # LOWERED THRESHOLD
    decision = "Shortlisted" if score >= 15 else "Rejected"

    results.append({
        "Resume": resume["Resume"],
        "Score": score,
        "Decision": decision
    })

# =========================
# CREATE DATAFRAME
# =========================

df = pd.DataFrame(results)

df = df.sort_values(by="Score", ascending=False)

print("\n===== RESUME RANKING =====\n")

print(df)

# =========================
# CREATE OUTPUTS FOLDER
# =========================

os.makedirs("outputs", exist_ok=True)

# =========================
# SAVE CSV REPORT
# =========================

output_path = "outputs/report.csv"

df.to_csv(output_path, index=False)

print(f"\nReport saved successfully at: {output_path}")