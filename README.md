# 🚀 CareerLens AI — AI-Powered Resume Screening & Job Recommendation Platform

An end-to-end, production-grade **AI-Powered Resume Screening, ATS Scorer, Job Matching, and Career Intelligence Platform**.

---

## 🌟 Key Capabilities

1. **Multi-Format Resume Ingestion**:
   - Automated text extraction for **PDF**, **DOCX**, and **TXT** files.
   - Clean normalization with fault-tolerant encodings.

2. **Deep NLP Candidate Profile Extraction**:
   - Identifies candidate contact information (Name, Email, Phone, LinkedIn, GitHub).
   - Extracts categorized technical skills across **1,500+ tech taxonomy skills** (AI/ML, Web, Cloud, DevOps, Data Eng, Databases, Soft Skills).
   - Parses education credentials, estimated years of experience, key projects, and industry certifications.
   - Calculates candidate's baseline **ATS Readiness Score (0-100)**.

3. **Job Description Parsing & Requirement Extraction**:
   - Parses custom pasted job descriptions or 12+ pre-loaded industry benchmark roles.
   - Identifies required skills, preferred qualifications, and minimum experience thresholds.

4. **Multi-Vector AI Matching Engine**:
   - **TF-IDF & N-Gram Cosine Similarity**: Lexical alignment between resume and JD.
   - **Weighted Skill Overlap Matrix**: Exact and category-level skill intersection.
   - **Experience & Domain Fit**: Years-of-experience alignment against job requirements.
   - **Comprehensive Composite Score (0-100)** with granular sub-score progress bars.

5. **AI Job Recommendation Engine**:
   - Continuously benchmarks candidate's profile against open tech roles.
   - Ranks top matching jobs with salary benchmarks, location, and missing skills.
   - 1-click **Simulate Match** button to jump into detailed evaluation.

6. **Skill Gap Analysis & Personalized Learning Roadmap**:
   - Identifies exact missing skills and categorizes them by priority.
   - Generates a **4-Phase Learning Roadmap** (Weeks 1-2, Weeks 3-4, Weeks 5-6).
   - Recommends tailored hands-on capstone projects based on missing skills.
   - Actionable ATS resume optimization bullet-point formulas.

7. **Interactive Glassmorphic Web Dashboard**:
   - Premium dark-mode UI with animated SVG circular gauges.
   - Live drag-and-drop file dropzone + 1-Click Instant Demo profiles (AI/ML Engineer, Full Stack Developer, Data Analyst).

---

## 🛠️ Technology Stack

| Layer | Technologies |
| :--- | :--- |
| **Backend & APIs** | Python 3.9+, FastAPI, Uvicorn, Pydantic |
| **Data Science & ML** | Scikit-Learn, NumPy, Pandas |
| **Document Parsers** | `pypdf`, `python-docx`, `re` NLP regex rules |
| **Frontend UI** | HTML5, Modern Vanilla CSS3 (Glassmorphic Design System), Vanilla JS |
| **Icons & Typography** | Google Fonts (Inter, Outfit, JetBrains Mono), Feather/Lucide SVG Icons |

---

## 🚀 Quick Start Guide

### 1. Clone & Setup
```bash
git clone https://github.com/MohithRaj1/AI-Resume-Screening-System.git
cd AI-Resume-Screening-System
```

### 2. Run with One Command
```bash
./run.sh
```
Or manually with:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn backend.app:app --host 0.0.0.0 --port 8000 --reload
```

### 3. Open the Dashboard
Navigate to [http://localhost:8000](http://localhost:8000) in your browser.

---

## 📂 Project Architecture

```
AI-Resume-Screening-System/
├── backend/
│   ├── app.py                      # FastAPI Application & REST Endpoints
│   ├── parsers/
│   │   ├── document_parser.py      # PDF, DOCX, TXT Text Extraction
│   │   ├── resume_extractor.py     # NLP Section, Skills, and Entity Extractor
│   │   ├── job_parser.py           # Job Description Parser
│   │   └── skills_db.py            # 1,500+ Categorized Skills Taxonomy
│   ├── matching/
│   │   └── matcher.py              # TF-IDF, Cosine Similarity & Weighted Matcher
│   ├── recommendation/
│   │   └── job_recommender.py      # Job Opportunity Compatibility Ranker
│   ├── roadmap/
│   │   └── gap_analyzer.py         # Skill Gap & Phased Career Roadmap Generator
│   └── data/
│       ├── job_database.json       # Curated Industry Job Postings
│       └── sample_resumes/         # Pre-configured Demo Resumes
├── frontend/
│   ├── index.html                  # Glassmorphic Single Page App UI
│   ├── style.css                   # Design Tokens & Glowing Dark Theme
│   └── app.js                      # Client Controller & SVG Gauge Renderers
├── test_pipeline.py                # Automated Verification Test Suite
├── requirements.txt                # Python Dependencies
├── run.sh                          # One-Click Launch Script
└── README.md                       # Documentation
```

---

## 🧪 Automated Testing

Run the test suite to verify all parsing, matching, and recommendation engines:
```bash
./venv/bin/python test_pipeline.py
```