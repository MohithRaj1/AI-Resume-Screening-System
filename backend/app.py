import os
from typing import Optional, Dict, Any, List
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse, FileResponse
from pydantic import BaseModel

from .parsers.document_parser import DocumentParser
from .parsers.resume_extractor import ResumeExtractor
from .parsers.job_parser import JobParser
from .matching.matcher import AIMatchingEngine
from .recommendation.job_recommender import JobRecommender
from .roadmap.gap_analyzer import SkillGapAndRoadmapAnalyzer

app = FastAPI(
    title="CareerLens AI - Resume Screening & Career Intelligence API",
    description="End-to-end AI platform for resume parsing, job matching, skill gap analysis, and career recommendations.",
    version="1.0.0"
)

# Enable CORS for development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

recommender = JobRecommender()

# Request Models
class MatchJobRequest(BaseModel):
    parsed_resume: Dict[str, Any]
    job_title: Optional[str] = "Target Job Role"
    job_description: str
    min_experience_years: Optional[int] = 0

class RoadmapRequest(BaseModel):
    missing_skills: List[str]
    target_role: Optional[str] = "Target Position"

class CustomJobRequest(BaseModel):
    title: str
    company: str
    location: str
    salary_range: Optional[str] = "Competitive"
    seniority: Optional[str] = "Mid-Level"
    min_experience_years: Optional[int] = 2
    required_skills: List[str]
    description: str


@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "service": "CareerLens AI Backend"}


@app.get("/api/sample-resumes")
async def get_sample_resumes():
    """Retrieve preloaded sample resumes for instant 1-click testing."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    samples_dir = os.path.join(base_dir, "data", "sample_resumes")
    
    samples = []
    if os.path.exists(samples_dir):
        for fname in sorted(os.listdir(samples_dir)):
            if fname.endswith(".txt"):
                fpath = os.path.join(samples_dir, fname)
                with open(fpath, "r", encoding="utf-8") as f:
                    content = f.read()
                
                title = fname.replace("_resume.txt", "").replace("_", " ").title()
                samples.append({
                    "id": fname,
                    "title": title,
                    "filename": fname,
                    "text": content
                })
    return {"samples": samples}


@app.get("/api/sample-jobs")
async def get_sample_jobs():
    """Retrieve curated industry job roles."""
    return {"jobs": recommender.get_all_jobs()}


@app.post("/api/jobs")
async def add_custom_job(job: CustomJobRequest):
    """Add a new job opening to the recommendation pool."""
    created = recommender.add_custom_job(job.dict())
    return {"status": "success", "job": created}


@app.post("/api/parse-resume")
async def parse_resume(
    file: Optional[UploadFile] = File(None),
    raw_text: Optional[str] = Form(None)
):
    """
    Upload and parse resume from PDF, DOCX, TXT file or raw text.
    """
    try:
        extracted_text = ""
        filename = "pasted_resume.txt"

        if file and file.filename:
            filename = file.filename
            content = await file.read()
            if not content:
                raise HTTPException(status_code=400, detail="Uploaded file is empty.")
            extracted_text = DocumentParser.extract_text_from_file(filename, content)
        elif raw_text and raw_text.strip():
            extracted_text = DocumentParser.clean_text(raw_text)
        else:
            raise HTTPException(status_code=400, detail="Please upload a resume file (PDF/DOCX/TXT) or provide raw resume text.")

        if not extracted_text or len(extracted_text.strip()) < 20:
            raise HTTPException(status_code=400, detail="Could not extract readable text from resume. Ensure the document is not an image-only scan.")

        parsed_data = ResumeExtractor.parse_full_resume(extracted_text)
        parsed_data["source_filename"] = filename

        return {
            "status": "success",
            "parsed_resume": parsed_data
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/match-job")
async def match_job(request: MatchJobRequest):
    """
    Match parsed candidate resume against specific Job Description.
    """
    try:
        parsed_job = JobParser.parse_job_description(
            request.job_title,
            request.job_description
        )
        if request.min_experience_years and request.min_experience_years > 0:
            parsed_job["experience"]["min_years"] = request.min_experience_years

        match_results = AIMatchingEngine.match_resume_to_job(
            request.parsed_resume,
            parsed_job
        )

        return {
            "status": "success",
            "parsed_job": parsed_job,
            "match_results": match_results
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/recommend-jobs")
async def recommend_jobs(parsed_resume: Dict[str, Any]):
    """
    Rank and recommend all open jobs for the given candidate profile.
    """
    try:
        recommendations = recommender.recommend_jobs_for_candidate(parsed_resume, top_n=10)
        return {
            "status": "success",
            "recommendations": recommendations,
            "total_evaluated": len(recommender.get_all_jobs())
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/learning-roadmap")
async def get_learning_roadmap(request: RoadmapRequest):
    """
    Generate personalized learning roadmap & resume tips for missing skills.
    """
    try:
        roadmap = SkillGapAndRoadmapAnalyzer.generate_roadmap(
            request.missing_skills,
            request.target_role or "Target Position"
        )
        return {
            "status": "success",
            "roadmap": roadmap
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Mount Frontend Static Assets
frontend_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "frontend")
if os.path.exists(frontend_dir):
    app.mount("/static", StaticFiles(directory=frontend_dir), name="static")

    @app.get("/")
    async def serve_index():
        return FileResponse(os.path.join(frontend_dir, "index.html"))
