# AI Resume Screening Dashboard

## Overview

AI Resume Screening Dashboard is an intelligent recruitment solution that automates resume screening and candidate evaluation using NLP and Large Language Models.

The system analyzes resumes, extracts candidate information, matches resumes against job descriptions, calculates ATS compatibility scores, and ranks candidates based on job fit.

---

## Features

- Resume Parsing
- ATS Score Calculation
- Job Description Matching
- Skill Extraction
- Candidate Ranking
- Resume Summarization
- Experience Analysis
- Education Extraction
- PDF Resume Upload
- Interactive Dashboard
- Docker Deployment

---

## Tech Stack

### Frontend
- Streamlit / React
- Plotly

### Backend
- FastAPI
- Python

### AI & NLP
- LangChain
- OpenAI / Groq
- Transformers
- Sentence Transformers

### Deployment
- Docker
- Docker Compose

---

## Architecture

Candidate Resume
        │
        ▼
Resume Parser
        │
        ▼
Skill Extraction Engine
        │
        ▼
ATS Matching Engine
        │
        ▼
LLM Evaluation Layer
        │
        ▼
Candidate Ranking Dashboard

---

## Installation

### Clone Repository

```bash
git clone https://github.com/ash76808/ai-resume-screening-dashboard.git
cd ai-resume-screening-dashboard
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create:

```text
.env
```

Add:

```env
GROQ_API_KEY=your_api_key
```

---

## Run Backend

```bash
uvicorn app.main:app --reload
```

---

## Run Frontend

```bash
streamlit run app.py
```

---

## Docker Deployment

```bash
docker compose up --build
```

---

## Example Workflow

1. Upload Resume
2. Upload Job Description
3. Extract Candidate Skills
4. Calculate ATS Score
5. Generate Candidate Summary
6. Rank Candidate
7. Download Report

---

## Screenshots

```text
screenshots/dashboard.png
screenshots/ats_score.png
screenshots/candidate_ranking.png
screenshots/resume_analysis.png
```

---

## Future Enhancements

- Multi Resume Comparison
- Interview Question Generation
- AI Hiring Assistant
- Candidate Chatbot
- Recruiter Analytics Dashboard
- Resume Improvement Suggestions

---

## Author

Ashok

AI / ML / Generative AI Engineer

GitHub:
https://github.com/ash76808
