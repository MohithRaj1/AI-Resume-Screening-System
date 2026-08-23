import re
from typing import Dict, List, Any
from .skills_db import SKILLS_DATABASE, SKILL_ALIASES

class JobParser:
    """
    Parses and extracts requirements from Job Descriptions (JDs).
    """

    @classmethod
    def extract_required_skills(cls, jd_text: str) -> Dict[str, Any]:
        """Extract categorized and flat list of skills from job description."""
        text_lower = jd_text.lower()
        categorized_skills: Dict[str, List[str]] = {}
        all_skills = set()

        for category, skill_list in SKILLS_DATABASE.items():
            found_in_cat = []
            for skill in skill_list:
                pattern = r'(?<![a-zA-Z0-9_#+])' + re.escape(skill.lower()) + r'(?![a-zA-Z0-9_#+])'
                if skill.lower() in ['c', 'r', 'go']:
                    pattern = r'\b' + re.escape(skill.lower()) + r'\b'
                elif skill.lower() == 'c++':
                    pattern = r'(?i)(?<![a-z0-9])c\+\+(?![a-z0-9])'
                elif skill.lower() == 'c#':
                    pattern = r'(?i)(?<![a-z0-9])c#(?![a-z0-9])'

                if re.search(pattern, text_lower):
                    found_in_cat.append(skill)
                    all_skills.add(skill)

            if found_in_cat:
                categorized_skills[category] = sorted(list(set(found_in_cat)))

        for alias, canonical in SKILL_ALIASES.items():
            pattern = r'\b' + re.escape(alias) + r'\b'
            if re.search(pattern, text_lower):
                all_skills.add(canonical)

        return {
            "categorized": categorized_skills,
            "all_skills": sorted(list(all_skills)),
            "total_skills_count": len(all_skills)
        }

    @classmethod
    def extract_experience_required(cls, jd_text: str) -> Dict[str, Any]:
        """Extract minimum years of experience and seniority level."""
        exp_matches = re.findall(r'(\d+)(?:\s*-\s*(\d+))?\+?\s*(?:years|yrs)(?:\s+of)?\s+(?:experience|exp)', jd_text, re.IGNORECASE)
        min_years = 0
        max_years = None

        if exp_matches:
            try:
                min_years = int(exp_matches[0][0])
                if exp_matches[0][1]:
                    max_years = int(exp_matches[0][1])
            except Exception:
                min_years = 0

        # Seniority level determination
        level = "Mid-Level"
        jd_lower = jd_text.lower()
        if any(w in jd_lower for w in ["principal", "staff", "director", "head of", "lead", "architect"]):
            level = "Lead / Principal"
        elif any(w in jd_lower for w in ["senior", "sr.", "sr "]):
            level = "Senior"
        elif any(w in jd_lower for w in ["junior", "jr.", "entry", "intern", "associate", "graduate"]):
            level = "Junior / Entry Level"

        return {
            "min_years": min_years,
            "max_years": max_years,
            "seniority_level": level
        }

    @classmethod
    def parse_job_description(cls, title: str, description: str) -> Dict[str, Any]:
        """Parse complete job description."""
        combined_text = f"{title}\n{description}"
        skills_info = cls.extract_required_skills(combined_text)
        exp_info = cls.extract_experience_required(combined_text)

        # Detect primary domain
        domain = "Software Engineering"
        combined_lower = combined_text.lower()
        if any(w in combined_lower for w in ["machine learning", "deep learning", "nlp", "llm", "ai engineer", "data scientist"]):
            domain = "AI & Machine Learning"
        elif any(w in combined_lower for w in ["data engineer", "etl", "spark", "snowflake", "bigquery"]):
            domain = "Data Engineering"
        elif any(w in combined_lower for w in ["devops", "cloud", "sre", "kubernetes", "terraform", "aws", "infrastructure"]):
            domain = "DevOps & Cloud"
        elif any(w in combined_lower for w in ["frontend", "react", "vue", "angular", "ui/ux", "web"]):
            domain = "Frontend Development"
        elif any(w in combined_lower for w in ["product manager", "scrum master", "project manager"]):
            domain = "Product & Management"

        return {
            "title": title or "Target Job Role",
            "domain": domain,
            "skills": skills_info,
            "experience": exp_info,
            "raw_text": description
        }
