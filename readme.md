# 🚀 TalentSync AI – Intelligent Resume Analyzer & Optimizer

> A GenAI-powered platform that analyzes resumes against job descriptions, identifies gaps using ATS and NLP techniques, and automatically optimizes resumes to improve hiring success.

---

## 📌 Overview

**TalentSync AI** is a full-stack backend system designed to simulate how modern recruitment systems evaluate candidates. It combines **resume parsing, ATS validation, semantic scoring, and AI-based optimization** into a single pipeline.

The platform helps users:

* Understand how well their resume matches a job
* Identify missing skills and weaknesses
* Improve resume quality using AI
* Export optimized resumes in professional formats

---

## 🧠 Key Features

### 🔍 Resume Parsing & Structuring

* Extracts text from **PDF/DOCX**
* Supports **OCR for scanned resumes**
* Converts raw text into structured JSON using **GenAI**

---

### 📊 ATS Health Check

* Detects:

  * Missing sections (skills, education, etc.)
  * Keyword gaps from Job Description
  * Weak action verbs
  * Poor achievement statements
  * Formatting issues

---

### 📈 Resume Scoring Engine

* Calculates:

  * JD Match Score
  * Skill Match Score
  * Experience Match Score
  * ATS Compatibility Score
  * Clarity & Impact Score

* Uses:

  * **TF-IDF**
  * **Cosine Similarity**
  * Rule-based evaluation

---

### 💡 Smart Insights Generator

* Converts technical outputs into:

  * ✅ Issues
  * 💡 Suggestions
  * ⭐ Strengths

---

### 🤖 AI Resume Optimizer

* Rewrites resume based on JD
* Improves:

  * Bullet points
  * Keywords
  * Clarity & impact
* Ensures:

  * ATS-friendly format
  * No false information (truth-preserving AI)

---

### 📄 Export Resume

* Download optimized resume in:

  * **DOCX**
  * **PDF**

---

### 🗄️ Data Storage

* PostgreSQL with **JSONB**
* Stores:

  * Structured resume
  * ATS results
  * Scores
  * AI insights

---

## 🏗️ System Architecture

```text
Resume Upload + Job Description
        ↓
Text Extraction (PDF/DOCX/OCR)
        ↓
Resume Structuring (GenAI → JSON)
        ↓
ATS Checker (Rule-based)
        ↓
Scoring Engine (NLP + Similarity)
        ↓
Insight Generator (Human-readable)
        ↓
AI Rewrite Agent (GenAI)
        ↓
Export (DOCX / PDF)
        ↓
Storage (PostgreSQL JSONB)
```

---

## ⚙️ Tech Stack

### 🧠 AI / NLP

* GenAI (OpenAI / Gemini)
* TF-IDF (Scikit-learn)
* Cosine Similarity

### 🖥️ Backend

* Python
* FastAPI
* Async APIs

### 📄 Resume Processing

* PyPDF
* python-docx
* Tesseract OCR
* pdf2image

### 🗄️ Database

* PostgreSQL
* JSONB

### 📤 Export

* python-docx
* ReportLab

---

## 📂 Project Structure

```bash
resume-analyzer/
│
├── main.py
├── services/
│   ├── extractor.py
│   ├── structurer.py
│   ├── ats_checker.py
│   ├── scorer.py
│   ├── insight_generator.py
│   ├── rewrite_agent.py
│   ├── export_docx.py
│   ├── export_pdf.py
│
├── models/
├── database/
├── exports/
└── requirements.txt
```

---

## 🚀 Getting Started

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/talentsync-ai.git
cd talentsync-ai
```

---

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3️⃣ Run the server

```bash
uvicorn main:app --reload
```

---

### 4️⃣ Test API

* POST `/analyze-resume`
* POST `/rewrite-resume`
* POST `/download-resume`

Use **Postman / Swagger UI**

---

## 📊 Example Output

```json
{
  "resume_score": {
    "final_resume_score_out_of_100": 72.5
  },
  "human_insights": {
    "issues": [
      "Missing certifications section",
      "Missing keywords: Docker"
    ],
    "suggestions": [
      "Add measurable achievements",
      "Use strong action verbs"
    ]
  }
}
```

---

## 🎯 Future Scope

* 🔹 Full AI Recruitment System
* 🔹 Candidate Ranking Dashboard
* 🔹 Interview Question Generator
* 🔹 Real-time Recruiter Insights
* 🔹 Cloud Deployment (AWS Lambda + API Gateway)

---

## 🧠 Key Learning Outcomes

* Designed **modular AI pipelines**
* Built **hybrid systems (rules + NLP + GenAI)**
* Implemented **ATS logic + resume scoring**
* Worked with **structured & unstructured data**
* Built **production-style backend architecture**

---

## 💡 Why This Project Stands Out

> This is not just a resume checker — it is a **complete AI-driven resume intelligence system** that mimics real-world hiring pipelines using modern AI and backend architecture.

---

## 👨‍💻 Author

**Divy Jani**
AI Engineer | Full Stack Developer | IoT + GenAI Enthusiast

---

## ⭐ Support

If you found this project useful:

* ⭐ Star this repo
* 🍴 Fork and contribute
* 📩 Share feedback


---

## 📜 License

<!-- This project is open-source and available under the MIT License. -->
