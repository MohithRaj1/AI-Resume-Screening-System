from typing import Dict, List, Any

class SkillGapAndRoadmapAnalyzer:
    """
    Analyzes skill discrepancies and creates actionable, personalized career
    learning roadmaps and resume ATS optimization tips.
    """

    SKILL_LEARNING_RESOURCES = {
        "Docker": {"type": "DevOps", "time": "1-2 Weeks", "resource": "Docker Official Docs & freeCodeCamp Docker Course", "proj": "Containerize a microservice with multi-stage build"},
        "Kubernetes": {"type": "DevOps", "time": "2-3 Weeks", "resource": "Kubernetes.io Tutorials & Mumshad Mannambeth CKA Prep", "proj": "Deploy a multi-pod cluster with ingress and configmaps"},
        "AWS": {"type": "Cloud", "time": "2-4 Weeks", "resource": "AWS Skill Builder & Stephane Maarek SAA course", "proj": "Deploy a serverless REST API using Lambda, API Gateway, and DynamoDB"},
        "Azure": {"type": "Cloud", "time": "2-3 Weeks", "resource": "Microsoft Learn AZ-900 / AZ-204 Modules", "proj": "Host an app on Azure App Services with Azure SQL"},
        "GCP": {"type": "Cloud", "time": "2-3 Weeks", "resource": "Google Cloud Skills Boost", "proj": "Deploy a containerized API to Google Cloud Run"},
        "PyTorch": {"type": "AI/ML", "time": "2-3 Weeks", "resource": "PyTorch Official 60-Minute Blitz & DeepLearning.AI", "proj": "Build a custom CNN / Transformer from scratch"},
        "TensorFlow": {"type": "AI/ML", "time": "2-3 Weeks", "resource": "TensorFlow in Practice Specialization (Coursera)", "proj": "Train and export a production Keras model to TF Serving"},
        "LangChain": {"type": "GenAI", "time": "1-2 Weeks", "resource": "LangChain Official Documentation & Harrison Chase deeplearning.ai tutorials", "proj": "Build an agentic RAG search pipeline over complex PDFs"},
        "RAG": {"type": "GenAI", "time": "1-2 Weeks", "resource": "Pinecone Learning Center & ChromaDB Guides", "proj": "Vector database hybrid search with semantic chunking and reranking"},
        "Power BI": {"type": "Analytics", "time": "1-2 Weeks", "resource": "Microsoft Power BI Guided Learning & Maven Analytics", "proj": "Interactive executive KPI dashboard with DAX calculations"},
        "Tableau": {"type": "Analytics", "time": "1-2 Weeks", "resource": "Tableau Public Free Training Videos", "proj": "Sales pipeline visual story and geospatial heatmaps"},
        "Apache Spark": {"type": "Data Eng", "time": "2-3 Weeks", "resource": "Databricks Academy & Learning Spark (O'Reilly)", "proj": "Batch ETL processing on 10M+ records with PySpark"},
        "Apache Kafka": {"type": "Data Eng", "time": "2 Weeks", "resource": "Confluent Developer Kafka 101", "proj": "Real-time streaming event pipeline with Kafka producers & consumers"},
        "FastAPI": {"type": "Backend", "time": "1 Week", "resource": "Tiangolo FastAPI Official Tutorial", "proj": "High-performance async API with Pydantic validation & JWT auth"},
        "React": {"type": "Frontend", "time": "2-3 Weeks", "resource": "React.dev Docs & Bob Ziroll Scrimba React Course", "proj": "Dynamic Single Page Dashboard with Zustand state management"},
        "TypeScript": {"type": "Frontend/Backend", "time": "1-2 Weeks", "resource": "TypeScript Handbook (microsoft.github.io)", "proj": "Refactor a JS project to strict TypeScript types and interfaces"},
        "GraphQL": {"type": "API", "time": "1 Week", "resource": "HowToGraphQL.com & Apollo GraphQL Docs", "proj": "Federated GraphQL API with schema queries and mutations"},
        "PostgreSQL": {"type": "Database", "time": "1 Week", "resource": "PostgreSQL Tutorial (postgresqltutorial.com)", "proj": "Normalized relational schema with indexes, triggers, and query optimization"}
    }

    @classmethod
    def generate_roadmap(cls, missing_skills: List[str], target_role: str = "Target Position") -> Dict[str, Any]:
        """
        Generate a phased learning roadmap based on missing skills.
        """
        if not missing_skills:
            return {
                "estimated_time_to_ready": "Ready Now (0-1 Week)",
                "summary": "You possess all key required skills for this role! Focus on portfolio presentation and interview prep.",
                "phases": [
                    {
                        "phase_number": 1,
                        "phase_title": "Portfolio Refinement & System Design",
                        "duration": "1 Week",
                        "focus_skills": ["System Design", "Clean Code", "Interview Prep"],
                        "action_items": [
                            "Review system design principles for your target seniority level.",
                            "Polish GitHub READMEs and ensure live demo links are functional.",
                            "Prepare STAR-method responses for technical project deep dives."
                        ]
                    }
                ],
                "recommended_projects": ["Production-ready End-to-End System Showcase with CI/CD"],
                "resume_tips": [
                    "Ensure all matched skills appear in both your Skills section and Work Experience bullet points.",
                    "Quantify accomplishments with metrics (e.g., 'Improved latency by 35%')."
                ]
            }

        # Select up to top 6 missing skills to prioritize
        priority_missing = missing_skills[:6]
        
        # Build phases
        phases = []
        
        # Phase 1: Core Fundamentals
        phase1_skills = priority_missing[:2]
        phases.append({
            "phase_number": 1,
            "phase_title": "Foundational Mastery & Core Tools",
            "duration": "Weeks 1 - 2",
            "focus_skills": phase1_skills,
            "action_items": [
                f"Master core concepts and official documentation for {', '.join(phase1_skills)}.",
                f"Build 2 mini exercises or code katas showcasing {phase1_skills[0] if phase1_skills else 'core technology'}.",
                "Integrate unit testing and clean architecture patterns."
            ]
        })

        # Phase 2: Frameworks & Advanced Application
        phase2_skills = priority_missing[2:4] if len(priority_missing) > 2 else [priority_missing[0]]
        phases.append({
            "phase_number": 2,
            "phase_title": "Integration & Framework Specialization",
            "duration": "Weeks 3 - 4",
            "focus_skills": phase2_skills,
            "action_items": [
                f"Implement complex workflows using {', '.join(phase2_skills)}.",
                "Connect data pipelines / backend endpoints with proper error handling and caching.",
                "Follow best practices for state management, scalability, and security."
            ]
        })

        # Phase 3: Capstone Project & Cloud Deployment
        phase3_skills = priority_missing[4:] if len(priority_missing) > 4 else priority_missing[-2:]
        phases.append({
            "phase_number": 3,
            "phase_title": "End-to-End Capstone Project & Deployment",
            "duration": "Weeks 5 - 6",
            "focus_skills": phase3_skills if phase3_skills else ["Docker", "Cloud Deployment"],
            "action_items": [
                "Build a comprehensive full-stack capstone project solving a real business problem.",
                f"Incorporate all newly acquired skills: {', '.join(priority_missing)}.",
                "Deploy on AWS/GCP/Render with automated CI/CD pipelines and interactive documentation."
            ]
        })

        # Recommended custom projects based on missing skills
        recommended_projects = []
        for skill in priority_missing:
            if skill in cls.SKILL_LEARNING_RESOURCES:
                recommended_projects.append(f"{cls.SKILL_LEARNING_RESOURCES[skill]['proj']} ({skill})")
        
        if not recommended_projects:
            recommended_projects = [
                f"Real-time {target_role} Dashboard with automated data pipelines and cloud deployment",
                f"Enterprise Microservices API integrating {', '.join(priority_missing[:3])}"
            ]

        # Resume improvement tips specifically for ATS
        resume_tips = [
            f"Explicitly add missing keywords ({', '.join(priority_missing[:3])}) to your Skills summary and experience bullets.",
            "Use the Google XYZ Formula: 'Accomplished [X] as measured by [Y], by doing [Z]'.",
            "Avoid multi-column tables or complex graphical headers that can confuse older ATS scanners.",
            "Include links to live project demos, GitHub repositories, and verifiable credentials."
        ]

        total_weeks = len(phases) * 2
        return {
            "estimated_time_to_ready": f"{total_weeks} Weeks (at 10-15 hrs/week)",
            "summary": f"Targeted roadmap to close {len(missing_skills)} skill gaps and elevate match readiness for {target_role}.",
            "priority_skills_to_learn": priority_missing,
            "phases": phases,
            "recommended_projects": recommended_projects[:4],
            "resume_tips": resume_tips
        }
