# Automated Resume Screening Tool

## Overview

The Automated Resume Screening Tool is an AI-powered ATS (Applicant Tracking System) simulation project built using Python, NLP, TF-IDF Vectorization, Cosine Similarity, and Streamlit.

This project helps recruiters automatically analyze resumes, compare them with job descriptions, calculate matching scores, rank candidates, and generate shortlist reports.

The system extracts text from PDF and DOCX resumes, processes the content using NLP techniques, and compares resumes against job requirements to identify the best candidates.

This project demonstrates practical applications of:
- Natural Language Processing (NLP)
- Resume Parsing
- Text Similarity
- AI-based Candidate Ranking
- HR Tech Automation
- Streamlit Dashboard Development

---

# Problem Statement

Recruiters receive hundreds or thousands of resumes for a single job opening. Manual resume screening is:
- time-consuming
- repetitive
- inconsistent
- inefficient

Modern companies use ATS (Applicant Tracking Systems) to automate resume screening and candidate shortlisting.

This project simulates a real ATS system using Python and Machine Learning concepts.

---

# Features

- PDF Resume Parsing
- DOCX Resume Parsing
- Resume Text Extraction
- Text Cleaning using Regex
- TF-IDF Vectorization
- Cosine Similarity Matching
- Resume Ranking
- Candidate Shortlisting
- CSV Report Generation
- Professional Streamlit Dashboard
- AI-Powered Resume Analysis
- Real-Time ATS Simulation

---

# Industry Relevance

This project is highly relevant for:
- Python Developer roles
- Data Analyst roles
- AI/ML Engineer roles
- NLP Engineer roles
- HR Tech roles
- Automation Engineer roles

The project demonstrates:
- NLP fundamentals
- AI-based ranking systems
- Text analytics
- Resume automation workflows
- ATS-style candidate screening

---

# Tech Stack

## Frontend
- Streamlit

## Backend
- Python

## Libraries Used
- Pandas
- Scikit-learn
- PyPDF2
- python-docx
- Regex

## NLP Techniques
- TF-IDF Vectorization
- Cosine Similarity

---

# Workflow

```text
Resume Upload
        ↓
Text Extraction
        ↓
Text Cleaning
        ↓
TF-IDF Vectorization
        ↓
Cosine Similarity Matching
        ↓
Resume Scoring
        ↓
Candidate Ranking
        ↓
Shortlist / Reject Decision
        ↓
CSV Report Generation
```

---

# Project Structure

```text
Automated-Resume-Screening-Tool/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── resumes/
│   ├── strong_resume.pdf
│   ├── average_resume.docx
│   └── weak_resume.pdf
│
├── outputs/
│   └── resume_report.csv
│
├── images/
│   ├── dashboard.png
│   ├── ranking_table.png
│   ├── csv_report.png
│   └── top_candidate.png
```

---

# Installation

## Step 1: Clone Repository

```bash
git clone YOUR_GITHUB_REPO_LINK
```

---

## Step 2: Open Project Folder

```bash
cd Automated-Resume-Screening-Tool
```

---

## Step 3: Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Requirements

```txt
streamlit
pandas
scikit-learn
PyPDF2
python-docx
```

---

# How to Run the Project

Run the following command:

```bash
streamlit run app.py
```

The application will open in your browser automatically.

---

# How It Works

## Step 1
Paste the Job Description into the dashboard.

## Step 2
Upload resumes in:
- PDF format
- DOCX format

## Step 3
Click:
```text
Analyze Resumes
```

## Step 4
The system:
- extracts resume text
- cleans the content
- compares resumes with the job description
- calculates similarity scores
- ranks candidates
- generates shortlist decisions

---

# Sample Job Description

```text
We are hiring a Python Developer.

Required Skills:
Python
Machine Learning
SQL
Pandas
NumPy
FastAPI
REST API
Git
Data Analysis
```

---

# Sample Output

| Resume | Score | Decision |
|---|---|---|
| strong_resume.pdf | 89.4% | Shortlisted |
| average_resume.docx | 63.7% | Shortlisted |
| weak_resume.pdf | 24.2% | Rejected |

---

# Dashboard Features

The Streamlit dashboard includes:
- Professional ATS UI
- Resume Upload Section
- Job Description Input
- Candidate Ranking Table
- Real-Time Metrics
- CSV Report Download
- Top Candidate Highlighting

---

# Screenshots

## Dashboard

Add screenshot:
```text
images/dashboard.png
```

## Ranking Table

Add screenshot:
```text
images/ranking_table.png
```

## CSV Report

Add screenshot:
```text
images/csv_report.png
```

## Top Candidate

Add screenshot:
```text
images/top_candidate.png
```

---

# Future Improvements

Possible future enhancements:
- Skill Extraction
- Resume Keyword Highlighting
- FastAPI Backend
- Next.js Frontend
- Database Integration
- AI Recommendation Engine
- Resume Classification
- BERT Embeddings
- Recruiter Login System
- Analytics Dashboard
- Chart Visualization

---

# Challenges Faced

- Extracting text from different resume formats
- Cleaning inconsistent resume data
- Handling invalid DOCX files
- Improving similarity accuracy
- Creating a professional ATS dashboard

---

# Learning Outcomes

Through this project, I learned:
- NLP basics
- Resume Parsing
- TF-IDF Vectorization
- Cosine Similarity
- Streamlit UI Development
- Python File Handling
- CSV Report Generation
- ATS Workflow Simulation
- GitHub Project Management

---

# Real-World Applications

This system can be used in:
- Recruitment platforms
- ATS software
- HR automation systems
- Resume ranking tools
- AI hiring platforms
- Talent acquisition systems

---

# Interview Questions

## Explain Your Project

“I built an AI-powered Automated Resume Screening Tool using Python, NLP, TF-IDF, Cosine Similarity, and Streamlit. The system extracts resume text from PDF and DOCX files, compares resumes with job descriptions, calculates similarity scores, ranks candidates, and generates shortlist reports through a professional ATS-style dashboard.”

---

# Author

## Kishor Kumar L

Computer Science Engineering (AI & ML)

Passionate about:
- Python Development
- AI & NLP
- Automation
- Data Science
- HR Tech Systems

---

# GitHub Topics

```text
python
streamlit
nlp
machine-learning
resume-screening
ats
tfidf
cosine-similarity
automation
hr-tech
```

---

# Conclusion

The Automated Resume Screening Tool demonstrates how AI and NLP can automate the hiring process by analyzing resumes, comparing them with job descriptions, and ranking candidates automatically.

This project simulates real-world ATS systems used by companies and showcases practical implementation of NLP, Machine Learning, and HR automation concepts using Python.


Author 

KISHOR KUMAR L