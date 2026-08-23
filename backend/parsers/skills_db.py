"""
Comprehensive Technical & Soft Skills Database for Resume & Job Parsing.
Organized into categorized domain dictionaries with alias mappings.
"""

SKILLS_DATABASE = {
    "Programming Languages": [
        "Python", "JavaScript", "TypeScript", "Java", "C++", "C#", "C", "Go", "Golang",
        "Rust", "Ruby", "PHP", "Swift", "Kotlin", "Scala", "R", "Dart", "MATLAB",
        "Perl", "Shell", "Bash", "PowerShell", "Solidity", "Haskell", "Julia", "Lua"
    ],
    "AI & Machine Learning": [
        "Machine Learning", "Deep Learning", "Natural Language Processing", "NLP",
        "Computer Vision", "Reinforcement Learning", "Generative AI", "GenAI", "LLMs",
        "Large Language Models", "Prompt Engineering", "RAG", "Retrieval-Augmented Generation",
        "PyTorch", "TensorFlow", "Keras", "Scikit-Learn", "XGBoost", "LightGBM", "CatBoost",
        "Hugging Face", "Transformers", "BERT", "GPT", "OpenAI API", "LangChain", "LlamaIndex",
        "Vector Databases", "ChromaDB", "Pinecone", "Faiss", "Milvus", "Qdrant", "Weaviate",
        "Spacy", "NLTK", "OpenCV", "MediaPipe", "YOLO", "Diffusion Models", "Stable Diffusion",
        "Fine-tuning", "LoRA", "RLHF", "MLflow", "Weights & Biases", "Neptune.ai", "DVC",
        "Feature Engineering", "Data Modeling", "Model Deployment", "ONNX", "TensorRT"
    ],
    "Data Science & Analytics": [
        "Pandas", "NumPy", "SciPy", "Statsmodels", "Data Analysis", "Exploratory Data Analysis", "EDA",
        "Data Visualization", "Matplotlib", "Seaborn", "Plotly", "Tableau", "Power BI", "Looker",
        "Metabase", "Excel", "Advanced Excel", "VBA", "A/B Testing", "Hypothesis Testing",
        "Statistical Modeling", "Time Series Analysis", "Predictive Modeling", "Quantitative Analysis"
    ],
    "Data Engineering & Big Data": [
        "SQL", "NoSQL", "Apache Spark", "PySpark", "Apache Kafka", "Apache Airflow", "Airflow",
        "Databricks", "Snowflake", "BigQuery", "Redshift", "Hadoop", "Hive", "Flink",
        "dbt", "Data Pipeline", "ETL", "ELT", "Data Warehousing", "Data Lake", "Delta Lake",
        "Presto", "Trino", "Cassandra", "MongoDB", "Redis", "Elasticsearch", "PostgreSQL", "MySQL"
    ],
    "Web & Frontend Development": [
        "HTML", "HTML5", "CSS", "CSS3", "SASS", "SCSS", "Tailwind CSS", "Bootstrap",
        "React", "React.js", "Next.js", "Vue.js", "Vue", "Nuxt.js", "Angular", "Svelte",
        "Redux", "Zustand", "Webpack", "Vite", "Responsive Design", "UI/UX", "Figma",
        "RESTful API", "GraphQL", "WebSockets", "PWA", "Microfrontends"
    ],
    "Backend & API Development": [
        "Node.js", "Express.js", "NestJS", "FastAPI", "Flask", "Django", "Spring Boot",
        "ASP.NET", "ASP.NET Core", "Ruby on Rails", "Laravel", "Gin", "Echo", "Fastify",
        "REST API", "gRPC", "SOAP", "Microservices", "Serverless", "API Gateway", "OAuth", "JWT",
        "Celery", "RabbitMQ", "ActiveMQ", "Kafka"
    ],
    "Cloud & Infrastructure": [
        "AWS", "Amazon Web Services", "Azure", "Microsoft Azure", "GCP", "Google Cloud Platform",
        "EC2", "S3", "Lambda", "ECS", "EKS", "RDS", "DynamoDB", "CloudFormation", "IAM",
        "Azure DevOps", "Google Cloud Functions", "App Engine", "Compute Engine",
        "Cloud Architecture", "Serverless Architecture", "VPC", "Route 53", "CloudFront"
    ],
    "DevOps & CI/CD": [
        "Docker", "Kubernetes", "K8s", "Terraform", "Ansible", "Helm", "Jenkins",
        "GitHub Actions", "GitLab CI", "CircleCI", "ArgoCD", "Prometheus", "Grafana",
        "ELK Stack", "Datadog", "New Relic", "Splunk", "Linux", "Unix", "Nginx", "Apache",
        "CI/CD", "Infrastructure as Code", "IaC", "Containerization"
    ],
    "Databases & Storage": [
        "PostgreSQL", "MySQL", "Oracle", "SQL Server", "SQLite", "MongoDB", "Redis",
        "Cassandra", "DynamoDB", "CouchDB", "Neo4j", "Elasticsearch", "Supabase", "Firebase",
        "Prisma", "SQLAlchemy", "Hibernate", "Entity Framework", "Database Indexing", "Query Optimization"
    ],
    "Software Engineering & Tools": [
        "Git", "GitHub", "GitLab", "Bitbucket", "Jira", "Confluence", "Postman", "Swagger",
        "Docker Desktop", "VS Code", "IntelliJ", "PyCharm", "Vim", "Agile", "Scrum",
        "Kanban", "Test-Driven Development", "TDD", "Unit Testing", "PyTest", "Jest",
        "Selenium", "Cypress", "Design Patterns", "Object-Oriented Programming", "OOP",
        "Functional Programming", "System Design", "Clean Architecture", "Code Review"
    ],
    "Cybersecurity & Networking": [
        "Cybersecurity", "Network Security", "Penetration Testing", "Ethical Hacking",
        "OWASP", "Cryptography", "SSL/TLS", "SOC 2", "ISO 27001", "GDPR", "Firewalls",
        "Wireshark", "SIEM", "Incident Response", "Vulnerability Assessment", "IAM"
    ],
    "Soft Skills & Management": [
        "Leadership", "Team Leadership", "Communication", "Problem Solving", "Critical Thinking",
        "Time Management", "Project Management", "Stakeholder Management", "Mentorship",
        "Cross-functional Collaboration", "Analytical Thinking", "Decision Making",
        "Adaptability", "Conflict Resolution", "Client Presentation"
    ]
}

# Skill synonyms & canonical mappings
SKILL_ALIASES = {
    "js": "JavaScript",
    "ts": "TypeScript",
    "py": "Python",
    "golang": "Go",
    "k8s": "Kubernetes",
    "reactjs": "React",
    "react.js": "React",
    "nextjs": "Next.js",
    "next.js": "Next.js",
    "vuejs": "Vue.js",
    "vue.js": "Vue.js",
    "nodejs": "Node.js",
    "node.js": "Node.js",
    "aws": "AWS",
    "amazon web services": "AWS",
    "gcp": "GCP",
    "google cloud": "GCP",
    "azure": "Azure",
    "ms azure": "Azure",
    "ml": "Machine Learning",
    "dl": "Deep Learning",
    "nlp": "Natural Language Processing",
    "cv": "Computer Vision",
    "genai": "Generative AI",
    "gen ai": "Generative AI",
    "llm": "LLMs",
    "large language model": "LLMs",
    "large language models": "LLMs",
    "rag": "RAG",
    "tf": "TensorFlow",
    "scikit learn": "Scikit-Learn",
    "sklearn": "Scikit-Learn",
    "postgres": "PostgreSQL",
    "psql": "PostgreSQL",
    "powerbi": "Power BI",
    "power-bi": "Power BI",
    "ci cd": "CI/CD",
    "ci/cd pipeline": "CI/CD",
    "iac": "Infrastructure as Code"
}
