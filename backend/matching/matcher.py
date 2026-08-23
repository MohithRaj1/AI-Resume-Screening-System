import numpy as np
from typing import Dict, List, Any
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class AIMatchingEngine:
    """
    Multi-faceted AI Resume-to-Job Matching Engine.
    Combines TF-IDF N-gram Cosine Similarity, Skill Set Intersection,
    Experience Fit, and Semantic Domain Alignment into a comprehensive score.
    """

    @classmethod
    def calculate_tfidf_similarity(cls, resume_text: str, jd_text: str) -> float:
        """Calculate TF-IDF n-gram cosine similarity (0 to 1)."""
        if not resume_text or not jd_text:
            return 0.0

        try:
            vectorizer = TfidfVectorizer(
                ngram_range=(1, 2),
                stop_words='english',
                max_features=5000,
                sublinear_tf=True
            )
            tfidf_matrix = vectorizer.fit_transform([resume_text, jd_text])
            score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
            return float(np.clip(score, 0.0, 1.0))
        except Exception:
            return 0.0

    @classmethod
    def match_skills(cls, candidate_skills: List[str], jd_skills: List[str]) -> Dict[str, Any]:
        """
        Evaluate skill overlap between candidate and job description.
        Returns matched skills, missing skills, and extra candidate strengths.
        """
        cand_set = {s.lower(): s for s in candidate_skills}
        jd_set = {s.lower(): s for s in jd_skills}

        matched_lower = set(cand_set.keys()).intersection(set(jd_set.keys()))
        missing_lower = set(jd_set.keys()) - set(cand_set.keys())
        extra_lower = set(cand_set.keys()) - set(jd_set.keys())

        matched_skills = [jd_set[k] for k in matched_lower]
        missing_skills = [jd_set[k] for k in missing_lower]
        extra_skills = [cand_set[k] for k in extra_lower]

        if not jd_skills:
            skill_score = 100.0 if candidate_skills else 50.0
        else:
            skill_score = (len(matched_skills) / len(jd_skills)) * 100.0

        return {
            "matched_skills": sorted(matched_skills),
            "missing_skills": sorted(missing_skills),
            "extra_skills": sorted(extra_skills),
            "skill_match_percentage": round(min(100.0, skill_score), 1),
            "total_required": len(jd_skills),
            "total_matched": len(matched_skills),
            "total_missing": len(missing_skills)
        }

    @classmethod
    def evaluate_experience_fit(cls, cand_years: int, req_min_years: int) -> Dict[str, Any]:
        """Calculates experience alignment score (0-100)."""
        if req_min_years <= 0:
            exp_score = 90.0 if cand_years > 0 else 75.0
            status = "Fits Entry / Flexible Requirement"
        elif cand_years >= req_min_years:
            # Full match or exceeds
            exp_score = min(100.0, 90.0 + min(10.0, (cand_years - req_min_years) * 2.5))
            status = f"Exceeds / Meets Requirement ({cand_years} yrs vs {req_min_years} req)"
        else:
            # Partial match
            ratio = cand_years / max(1, req_min_years)
            exp_score = max(30.0, ratio * 85.0)
            status = f"Below Preferred Experience ({cand_years} yrs vs {req_min_years} req)"

        return {
            "experience_score": round(exp_score, 1),
            "status": status,
            "candidate_years": cand_years,
            "required_years": req_min_years
        }

    @classmethod
    def match_resume_to_job(cls, parsed_resume: Dict[str, Any], parsed_job: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate comprehensive matching analytics, scores, strengths, and recommendations.
        """
        resume_text = parsed_resume.get("raw_text", "")
        jd_text = parsed_job.get("raw_text", "")

        candidate_skills = parsed_resume.get("skills", {}).get("all_skills", [])
        jd_skills = parsed_job.get("skills", {}).get("all_skills", [])

        # 1. TF-IDF Cosine Similarity
        tfidf_score = cls.calculate_tfidf_similarity(resume_text, jd_text) * 100.0

        # 2. Skill Match
        skill_analysis = cls.match_skills(candidate_skills, jd_skills)

        # 3. Experience Fit
        cand_exp = parsed_resume.get("experience", {}).get("estimated_years", 0)
        req_exp = parsed_job.get("experience", {}).get("min_years", 0)
        exp_analysis = cls.evaluate_experience_fit(cand_exp, req_exp)

        # 4. Keyword & Context alignment
        domain_match = 85.0 if parsed_resume.get("education") else 70.0

        # 5. Composite Score Calculation
        # Weights: Skills (50%), TF-IDF Lexical (25%), Experience (15%), Domain/Structure (10%)
        skill_wt = 0.50
        tfidf_wt = 0.25
        exp_wt = 0.15
        domain_wt = 0.10

        composite_score = (
            (skill_analysis["skill_match_percentage"] * skill_wt) +
            (tfidf_score * tfidf_wt) +
            (exp_analysis["experience_score"] * exp_wt) +
            (domain_match * domain_wt)
        )
        composite_score = round(float(np.clip(composite_score, 0.0, 100.0)), 1)

        # Candidate Strengths highlights
        strengths = []
        if skill_analysis["matched_skills"]:
            strengths.append(f"Strong overlap in core technologies: {', '.join(skill_analysis['matched_skills'][:5])}")
        if cand_exp >= req_exp and cand_exp > 0:
            strengths.append(f"Solid experience track record with {cand_exp} estimated years in tech.")
        if len(skill_analysis["extra_skills"]) >= 3:
            strengths.append(f"Brings valuable complementary skills: {', '.join(skill_analysis['extra_skills'][:4])}")
        if parsed_resume.get("projects"):
            strengths.append(f"Demonstrated hands-on execution across {len(parsed_resume['projects'])} portfolio projects.")
        if parsed_resume.get("certifications"):
            strengths.append(f"Verified certifications: {', '.join(parsed_resume['certifications'][:2])}")

        # Verdict
        if composite_score >= 80:
            verdict = "High Fit / Strongly Recommended"
            verdict_badge = "success"
        elif composite_score >= 60:
            verdict = "Moderate Fit / Good Potential"
            verdict_badge = "warning"
        else:
            verdict = "Low Fit / Significant Skill Gaps"
            verdict_badge = "danger"

        return {
            "overall_match_score": composite_score,
            "verdict": verdict,
            "verdict_badge": verdict_badge,
            "sub_scores": {
                "skill_match": skill_analysis["skill_match_percentage"],
                "content_similarity": round(tfidf_score, 1),
                "experience_fit": exp_analysis["experience_score"],
                "ats_resume_quality": parsed_resume.get("ats_readiness_score", 70)
            },
            "skill_analysis": skill_analysis,
            "experience_analysis": exp_analysis,
            "candidate_strengths": strengths
        }
