import re
from typing import Dict, List, Any, Optional
from .skills_db import SKILLS_DATABASE, SKILL_ALIASES

class ResumeExtractor:
    """
    NLP and Regex-based Information Extractor for parsed Resumes.
    Extracts Personal Info, Categorized Skills, Education, Work Experience,
    Projects, and Certifications.
    """

    EMAIL_PATTERN = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,7}\b'
    PHONE_PATTERN = r'(?:(?:\+?\d{1,3}[-.\s]?)?(?:\(?\d{3}\)?[-.\s]?)?\d{3}[-.\s]?\d{4}|\b\d{10}\b)'
    LINKEDIN_PATTERN = r'(?:https?://)?(?:www\.)?linkedin\.com/in/[a-zA-Z0-9_-]+'
    GITHUB_PATTERN = r'(?:https?://)?(?:www\.)?github\.com/[a-zA-Z0-9_-]+'

    DEGREE_PATTERNS = [
        r"\b(?:B\.?Tech|B\.?E\.?|B\.?S\.?|B\.?Sc|BCA|Bachelor(?:'s)?(?:\s+of\s+[A-Za-z\s]+)?)\b",
        r"\b(?:M\.?Tech|M\.?E\.?|M\.?S\.?|M\.?Sc|MCA|Master(?:'s)?(?:\s+of\s+[A-Za-z\s]+)?|MBA)\b",
        r"\b(?:Ph\.?D|Doctorate|Doctor\s+of\s+Philosophy)\b",
        r"\b(?:Associate(?:'s)?\s+Degree|Diploma)\b"
    ]

    SECTION_HEADERS = {
        "experience": ["experience", "work experience", "employment history", "professional experience", "work history"],
        "education": ["education", "academic background", "academics", "qualifications", "educational background"],
        "skills": ["skills", "technical skills", "core competencies", "technologies", "skill set", "areas of expertise"],
        "projects": ["projects", "personal projects", "academic projects", "key projects", "notable projects"],
        "certifications": ["certifications", "certificates", "licenses", "courses & certifications", "credentials"],
        "summary": ["summary", "professional summary", "about me", "profile", "executive summary", "objective"]
    }

    @classmethod
    def extract_personal_info(cls, text: str) -> Dict[str, Any]:
        """Extract name, email, phone, linkedin, and github."""
        email_match = re.search(cls.EMAIL_PATTERN, text)
        email = email_match.group(0) if email_match else ""

        phone_match = re.search(cls.PHONE_PATTERN, text)
        phone = phone_match.group(0) if phone_match else ""

        linkedin_match = re.search(cls.LINKEDIN_PATTERN, text, re.IGNORECASE)
        linkedin = linkedin_match.group(0) if linkedin_match else ""

        github_match = re.search(cls.GITHUB_PATTERN, text, re.IGNORECASE)
        github = github_match.group(0) if github_match else ""

        # Extract name heuristic (Usually top 1-3 lines before sections)
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        name = "Candidate"
        for line in lines[:5]:
            # If line is not an email, phone, or generic heading
            if (not re.search(cls.EMAIL_PATTERN, line) and
                not re.search(cls.PHONE_PATTERN, line) and
                len(line.split()) in [2, 3, 4] and
                not any(k in line.lower() for k in ["resume", "curriculum", "vitae", "profile", "summary"])):
                name = line
                break

        return {
            "name": name,
            "email": email,
            "phone": phone,
            "linkedin": linkedin,
            "github": github
        }

    @classmethod
    def extract_skills(cls, text: str) -> Dict[str, Any]:
        """
        Scan text for technical and domain skills categorized by domain.
        Returns both a categorized dictionary and a flat deduplicated list.
        """
        text_lower = text.lower()
        extracted_categorized: Dict[str, List[str]] = {}
        all_found_skills = set()

        for category, skill_list in SKILLS_DATABASE.items():
            matched_in_category = []
            for skill in skill_list:
                # Skill matching with word boundary protection
                pattern = r'(?<![a-zA-Z0-9_#+])' + re.escape(skill.lower()) + r'(?![a-zA-Z0-9_#+])'
                # Special cases for C, C++, C#, R, Go
                if skill.lower() in ['c', 'r', 'go']:
                    pattern = r'\b' + re.escape(skill.lower()) + r'\b'
                elif skill.lower() == 'c++':
                    pattern = r'(?i)(?<![a-z0-9])c\+\+(?![a-z0-9])'
                elif skill.lower() == 'c#':
                    pattern = r'(?i)(?<![a-z0-9])c#(?![a-z0-9])'

                if re.search(pattern, text_lower):
                    matched_in_category.append(skill)
                    all_found_skills.add(skill)

            if matched_in_category:
                extracted_categorized[category] = sorted(list(set(matched_in_category)))

        # Also check alias mappings
        for alias, canonical in SKILL_ALIASES.items():
            pattern = r'\b' + re.escape(alias) + r'\b'
            if re.search(pattern, text_lower):
                all_found_skills.add(canonical)

        return {
            "categorized": extracted_categorized,
            "all_skills": sorted(list(all_found_skills)),
            "total_skills_count": len(all_found_skills)
        }

    @classmethod
    def split_into_sections(cls, text: str) -> Dict[str, str]:
        """Segments resume into major sections based on headers."""
        lines = text.split('\n')
        sections = {key: [] for key in cls.SECTION_HEADERS}
        sections["header"] = []
        current_section = "header"

        for line in lines:
            line_clean = line.strip().lower()
            # Check if this line matches any known section header
            matched_sec = None
            if len(line_clean) < 40:
                for sec_name, header_list in cls.SECTION_HEADERS.items():
                    for header in header_list:
                        if line_clean == header or line_clean.startswith(header + ":") or line_clean.startswith(header + " -"):
                            matched_sec = sec_name
                            break
                    if matched_sec:
                        break

            if matched_sec:
                current_section = matched_sec
            else:
                sections[current_section].append(line)

        return {k: "\n".join(v).strip() for k, v in sections.items()}

    @classmethod
    def extract_education(cls, text: str) -> List[Dict[str, str]]:
        """Extract education credentials, institutions, and years."""
        education_records = []
        lines = text.split('\n')

        year_pattern = r'\b(19\d{2}|20\d{2})\b'

        for i, line in enumerate(lines):
            for deg_pat in cls.DEGREE_PATTERNS:
                deg_match = re.search(deg_pat, line, re.IGNORECASE)
                if deg_match:
                    degree_name = deg_match.group(0)
                    # Look for year in current or nearby line
                    years = re.findall(year_pattern, line)
                    if not years and i + 1 < len(lines):
                        years = re.findall(year_pattern, lines[i+1])
                    
                    year_str = " - ".join(years) if years else "N/A"

                    # Look for institution heuristic in surrounding lines
                    institution = "University / College"
                    context_chunk = " ".join(lines[max(0, i-1):min(len(lines), i+3)])
                    inst_match = re.search(r'(?:University|Institute|College|Academy|School|IIT|NIT|BITS|Stanford|MIT|Harvard)[A-Za-z\s,.-]+', context_chunk, re.IGNORECASE)
                    if inst_match:
                        institution = inst_match.group(0).split('\n')[0].strip()[:60]

                    education_records.append({
                        "degree": degree_name,
                        "institution": institution,
                        "year": year_str,
                        "details": line.strip()
                    })
                    break

        if not education_records:
            # Fallback scan entire text for degrees
            for deg_pat in cls.DEGREE_PATTERNS:
                matches = re.finditer(deg_pat, text, re.IGNORECASE)
                for m in matches:
                    education_records.append({
                        "degree": m.group(0),
                        "institution": "Relevant University / Institution",
                        "year": "Completed",
                        "details": m.group(0)
                    })

        # Deduplicate
        unique_records = []
        seen_degrees = set()
        for r in education_records:
            key = (r['degree'].lower(), r['year'])
            if key not in seen_degrees:
                seen_degrees.add(key)
                unique_records.append(r)

        return unique_records

    @classmethod
    def estimate_experience_years(cls, text: str) -> Dict[str, Any]:
        """Estimate candidate's total years of experience and extract timeline highlights."""
        year_ranges = re.findall(r'\b(20\d{2}|19\d{2})\s*(?:-|–|to|until)\s*(20\d{2}|Present|Current|Now)\b', text, re.IGNORECASE)
        total_years = 0
        current_year = 2026

        roles_detected = []
        common_titles = [
            "Software Engineer", "Senior Software Engineer", "Full Stack Developer",
            "Data Scientist", "Machine Learning Engineer", "AI Engineer", "DevOps Engineer",
            "Cloud Architect", "Frontend Developer", "Backend Developer", "Product Manager",
            "Data Analyst", "Intern", "Research Assistant", "Tech Lead"
        ]

        for title in common_titles:
            if re.search(r'\b' + re.escape(title) + r'\b', text, re.IGNORECASE):
                roles_detected.append(title)

        calculated_spans = []
        for start_str, end_str in year_ranges:
            try:
                start = int(start_str)
                end = current_year if end_str.lower() in ['present', 'current', 'now'] else int(end_str)
                span = max(0, end - start)
                if span <= 30: # sanity check
                    calculated_spans.append(span)
            except Exception:
                continue

        if calculated_spans:
            total_years = min(sum(calculated_spans), 25)
        else:
            # Check for explicit phrases like "3+ years of experience"
            exp_phrase = re.search(r'(\d+)\+?\s*(?:years|yrs)(?:\s+of)?\s+experience', text, re.IGNORECASE)
            if exp_phrase:
                total_years = int(exp_phrase.group(1))

        exp_level = "Entry Level"
        if total_years >= 6:
            exp_level = "Lead / Staff / Principal"
        elif total_years >= 3:
            exp_level = "Mid-Senior Level"
        elif total_years >= 1:
            exp_level = "Junior / Associate"

        return {
            "estimated_years": total_years,
            "experience_level": exp_level,
            "roles_detected": roles_detected
        }

    @classmethod
    def extract_projects(cls, text: str, sections: Dict[str, str]) -> List[Dict[str, str]]:
        """Extract project entries with titles and summary."""
        project_text = sections.get("projects", "")
        if not project_text:
            project_text = text

        projects = []
        # Look for bullet points or numbered project items
        lines = [l.strip() for l in project_text.split('\n') if l.strip()]
        current_project = None

        for line in lines:
            if line.startswith(('•', '-', '*', '1.', '2.', '3.', '4.', '5.')) and len(line) > 15:
                if len(line.split()) < 10 and not current_project:
                    current_project = {"title": line.lstrip('•-*12345. '), "description": ""}
                elif current_project:
                    current_project["description"] += " " + line.lstrip('•-*12345. ')
                    if len(current_project["description"]) > 40:
                        projects.append(current_project)
                        current_project = None
            elif len(line) < 50 and any(keyword in line.lower() for keyword in ["system", "app", "model", "platform", "pipeline", "dashboard", "detector", "ai", "bot"]):
                if current_project:
                    projects.append(current_project)
                current_project = {"title": line, "description": ""}

        if current_project:
            projects.append(current_project)

        return projects[:6]

    @classmethod
    def extract_certifications(cls, text: str, sections: Dict[str, str]) -> List[str]:
        """Extract listed certifications and credentials."""
        cert_text = sections.get("certifications", "")
        combined = cert_text + "\n" + text
        found_certs = []

        cert_keywords = [
            "AWS Certified Solutions Architect", "AWS Certified Developer", "AWS Certified Cloud Practitioner",
            "Google Cloud Professional Data Engineer", "Google Cloud Associate Cloud Engineer",
            "Microsoft Certified: Azure Fundamentals", "Microsoft Certified: Azure Developer",
            "Certified Kubernetes Administrator (CKA)", "Certified Kubernetes Application Developer (CKAD)",
            "TensorFlow Developer Certificate", "DeepLearning.AI", "Meta Front-End Developer",
            "PMP", "Scrum Master", "CompTIA Security+", "CISSP", "Databricks Certified"
        ]

        for cert in cert_keywords:
            if re.search(re.escape(cert), combined, re.IGNORECASE):
                found_certs.append(cert)

        # Also extract lines from the certifications section
        if cert_text:
            for line in cert_text.split('\n'):
                line_c = line.strip().lstrip('•-*123456789. ')
                if line_c and len(line_c) > 5 and len(line_c) < 80 and line_c not in found_certs:
                    found_certs.append(line_c)

        return list(dict.fromkeys(found_certs))[:8]

    @classmethod
    def parse_full_resume(cls, raw_text: str) -> Dict[str, Any]:
        """Orchestrates comprehensive resume parsing into clean structured profile."""
        personal_info = cls.extract_personal_info(raw_text)
        skills_info = cls.extract_skills(raw_text)
        sections = cls.split_into_sections(raw_text)
        education = cls.extract_education(raw_text)
        experience = cls.estimate_experience_years(raw_text)
        projects = cls.extract_projects(raw_text, sections)
        certifications = cls.extract_certifications(raw_text, sections)

        summary = sections.get("summary", "")
        if not summary:
            # Fallback first 300 chars of header
            summary = raw_text[:300].replace('\n', ' ') + "..."

        # Calculate candidate profile strength score (ATS Readiness out of 100)
        ats_readiness = 40  # base
        if len(skills_info["all_skills"]) >= 8: ats_readiness += 20
        elif len(skills_info["all_skills"]) >= 4: ats_readiness += 10
        if education: ats_readiness += 15
        if experience["estimated_years"] > 0: ats_readiness += 15
        if projects: ats_readiness += 5
        if certifications: ats_readiness += 5
        ats_readiness = min(100, ats_readiness)

        return {
            "personal_info": personal_info,
            "skills": skills_info,
            "education": education,
            "experience": experience,
            "projects": projects,
            "certifications": certifications,
            "summary": summary,
            "ats_readiness_score": ats_readiness,
            "raw_text_length": len(raw_text),
            "raw_text": raw_text
        }
