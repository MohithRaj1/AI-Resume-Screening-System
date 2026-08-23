import json
import os
from typing import List, Dict, Any
from ..matching.matcher import AIMatchingEngine
from ..parsers.job_parser import JobParser

class JobRecommender:
    """
    Ranks and recommends job opportunities for a candidate profile based on
    multi-dimensional skill compatibility, experience fit, and semantic relevance.
    """

    def __init__(self, database_path: str = None):
        if database_path is None:
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            database_path = os.path.join(base_dir, "data", "job_database.json")
        self.database_path = database_path
        self.jobs = self._load_jobs()

    def _load_jobs(self) -> List[Dict[str, Any]]:
        """Load job listings from JSON database."""
        try:
            if os.path.exists(self.database_path):
                with open(self.database_path, "r", encoding="utf-8") as f:
                    return json.load(f)
            return []
        except Exception as e:
            print(f"Warning: Could not load jobs database: {e}")
            return []

    def get_all_jobs(self) -> List[Dict[str, Any]]:
        """Return all available job listings."""
        return self.jobs

    def add_custom_job(self, job_dict: Dict[str, Any]) -> Dict[str, Any]:
        """Add a custom job description into the active pool."""
        if "id" not in job_dict:
            job_dict["id"] = f"custom-job-{len(self.jobs) + 1}"
        self.jobs.append(job_dict)
        return job_dict

    def recommend_jobs_for_candidate(self, parsed_resume: Dict[str, Any], top_n: int = 10) -> List[Dict[str, Any]]:
        """
        Evaluate candidate profile against all jobs and rank by compatibility score.
        """
        results = []
        candidate_skills = parsed_resume.get("skills", {}).get("all_skills", [])
        cand_exp = parsed_resume.get("experience", {}).get("estimated_years", 0)

        for job in self.jobs:
            # Parse job requirements
            parsed_job = JobParser.parse_job_description(
                job.get("title", ""),
                job.get("description", "") + " " + " ".join(job.get("required_skills", []))
            )
            # Ensure required skills from DB are included
            db_req_skills = job.get("required_skills", [])
            for s in db_req_skills:
                if s not in parsed_job["skills"]["all_skills"]:
                    parsed_job["skills"]["all_skills"].append(s)

            parsed_job["experience"]["min_years"] = job.get("min_experience_years", parsed_job["experience"]["min_years"])

            # Run full match
            match_res = AIMatchingEngine.match_resume_to_job(parsed_resume, parsed_job)

            results.append({
                "job_id": job.get("id"),
                "title": job.get("title"),
                "company": job.get("company"),
                "location": job.get("location"),
                "salary_range": job.get("salary_range"),
                "seniority": job.get("seniority"),
                "min_experience_years": job.get("min_experience_years"),
                "required_skills": job.get("required_skills", []),
                "match_score": match_res["overall_match_score"],
                "verdict": match_res["verdict"],
                "verdict_badge": match_res["verdict_badge"],
                "matched_skills": match_res["skill_analysis"]["matched_skills"],
                "missing_skills": match_res["skill_analysis"]["missing_skills"],
                "sub_scores": match_res["sub_scores"],
                "description": job.get("description")
            })

        # Sort descending by match score
        results.sort(key=lambda x: x["match_score"], reverse=True)
        return results[:top_n]
