"""Curated skill dictionary used by the local analyzer.

Each entry maps a canonical skill name to the set of aliases that may appear
in a resume or job description. Matching is case-insensitive and
word-boundary aware, so "go" will not match inside "google".
"""

SKILLS: dict[str, list[str]] = {
    # Languages
    "Python": ["python"],
    "JavaScript": ["javascript", "js"],
    "TypeScript": ["typescript", "ts"],
    "Java": ["java"],
    "Go": ["go", "golang"],
    "C++": ["c++", "cpp"],
    "C#": ["c#", "csharp"],
    "Rust": ["rust"],
    "SQL": ["sql"],
    "HTML": ["html", "html5"],
    "CSS": ["css", "css3"],
    "Bash": ["bash", "shell scripting"],
    "Kotlin": ["kotlin"],
    "Swift": ["swift"],
    "Ruby": ["ruby"],
    "PHP": ["php"],
    "Scala": ["scala"],
    "R": ["r"],

    # Frontend
    "React": ["react", "react.js", "reactjs"],
    "Next.js": ["next.js", "nextjs", "next js"],
    "Vue": ["vue", "vue.js", "vuejs"],
    "Angular": ["angular"],
    "Svelte": ["svelte", "sveltekit"],
    "Redux": ["redux"],
    "Tailwind CSS": ["tailwind", "tailwindcss", "tailwind css"],
    "Vite": ["vite"],
    "Webpack": ["webpack"],
    "Sass": ["sass", "scss"],

    # Backend / frameworks
    "Node.js": ["node", "node.js", "nodejs"],
    "Express": ["express", "express.js", "expressjs"],
    "FastAPI": ["fastapi"],
    "Django": ["django"],
    "Flask": ["flask"],
    "Spring Boot": ["spring", "spring boot", "springboot"],
    "GraphQL": ["graphql"],
    "REST APIs": ["rest", "rest api", "restful", "rest apis"],
    "gRPC": ["grpc"],
    "WebSockets": ["websocket", "websockets"],
    "Microservices": ["microservice", "microservices"],

    # Data / AI
    "PyTorch": ["pytorch", "torch"],
    "TensorFlow": ["tensorflow"],
    "scikit-learn": ["scikit-learn", "sklearn", "scikit learn"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "LLMs": ["llm", "llms", "large language model", "large language models"],
    "OpenAI API": ["openai", "gpt-4", "gpt-5", "chatgpt api"],
    "LangChain": ["langchain"],
    "RAG": ["rag", "retrieval-augmented generation", "retrieval augmented generation"],
    "Prompt Engineering": ["prompt engineering"],
    "Vector Databases": ["vector database", "vector databases", "pinecone", "weaviate", "pgvector", "faiss"],
    "NLP": ["nlp", "natural language processing"],
    "Computer Vision": ["computer vision", "opencv"],
    "Machine Learning": ["machine learning", "ml"],
    "Deep Learning": ["deep learning"],
    "Data Analysis": ["data analysis", "data analytics"],
    "Spark": ["spark", "pyspark"],
    "Airflow": ["airflow"],

    # Databases
    "PostgreSQL": ["postgres", "postgresql"],
    "MySQL": ["mysql"],
    "MongoDB": ["mongo", "mongodb"],
    "Redis": ["redis"],
    "SQLite": ["sqlite"],
    "Elasticsearch": ["elasticsearch", "elastic search"],
    "DynamoDB": ["dynamodb"],
    "Kafka": ["kafka"],
    "RabbitMQ": ["rabbitmq"],

    # Cloud / DevOps
    "AWS": ["aws", "amazon web services", "ec2", "s3", "lambda"],
    "GCP": ["gcp", "google cloud"],
    "Azure": ["azure"],
    "Docker": ["docker"],
    "Kubernetes": ["kubernetes", "k8s"],
    "Terraform": ["terraform"],
    "CI/CD": ["ci/cd", "cicd", "continuous integration", "continuous deployment"],
    "GitHub Actions": ["github actions"],
    "Jenkins": ["jenkins"],
    "Linux": ["linux", "unix"],
    "Nginx": ["nginx"],
    "Serverless": ["serverless"],
    "Monitoring": ["prometheus", "grafana", "datadog", "observability"],

    # Practices / tools
    "Git": ["git"],
    "Agile": ["agile", "scrum", "kanban"],
    "TDD": ["tdd", "test-driven development", "test driven development"],
    "Unit Testing": ["unit test", "unit tests", "unit testing", "pytest", "jest"],
    "System Design": ["system design", "distributed systems"],
    "OAuth": ["oauth", "oauth2", "jwt", "authentication"],
    "Accessibility": ["accessibility", "a11y", "wcag"],
    "Performance Optimization": ["performance optimization", "performance tuning"],
    "Code Review": ["code review", "code reviews"],
}
