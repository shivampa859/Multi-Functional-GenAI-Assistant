
import re


SKILL_CATEGORIES = {
    "Programming Languages": [
        "Python", "Java", "C", "C++", "JavaScript", "TypeScript", "R", "SQL"
    ],
    "Data Analysis": [
        "Pandas", "NumPy", "Matplotlib", "Seaborn", "Excel", "Power BI",
        "Tableau", "Statistics", "Data Visualization"
    ],
    "Machine Learning": [
        "Machine Learning", "Scikit-learn", "Regression", "Classification",
        "Clustering", "XGBoost", "Feature Engineering", "Model Evaluation"
    ],
    "Deep Learning": [
        "Deep Learning", "TensorFlow", "PyTorch", "Keras", "CNN",
        "RNN", "LSTM", "YOLO", "Computer Vision", "OpenCV"
    ],
    "Generative AI": [
        "Generative AI", "LLM", "LLMs", "LangChain", "LangGraph",
        "RAG", "Retrieval Augmented Generation", "Prompt Engineering",
        "Hugging Face", "Transformers", "Gemini", "GPT"
    ],
    "Databases": [
        "MySQL", "PostgreSQL", "MongoDB", "SQLite", "SQL Server",
        "Oracle", "ChromaDB", "FAISS"
    ],
    "Deployment and Tools": [
        "Flask", "FastAPI", "Django", "Streamlit", "Docker",
        "Git", "GitHub", "AWS", "Azure", "Google Cloud"
    ]
}


def normalize_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9+#.\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_skills(text):
    if not text or not text.strip():
        raise ValueError("Text cannot be empty.")

    normalized_text = normalize_text(text)
    extracted_skills = {}

    for category, skills in SKILL_CATEGORIES.items():
        matched_skills = []

        for skill in skills:
            normalized_skill = normalize_text(skill)
            pattern = r"(?<![a-z0-9])" + re.escape(normalized_skill) + r"(?![a-z0-9])"

            if re.search(pattern, normalized_text):
                matched_skills.append(skill)

        if matched_skills:
            extracted_skills[category] = matched_skills

    return extracted_skills


def compare_skills(resume_skills, required_skills):
    resume_skill_list = {
        skill.lower()
        for skills in resume_skills.values()
        for skill in skills
    }

    required_skill_list = {
        skill.lower()
        for skills in required_skills.values()
        for skill in skills
    }

    matched_skills = sorted(resume_skill_list.intersection(required_skill_list))
    missing_skills = sorted(required_skill_list - resume_skill_list)

    total_required = len(required_skill_list)
    match_percentage = (
        round((len(matched_skills) / total_required) * 100, 2)
        if total_required else 0
    )

    return {
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "match_percentage": match_percentage
    }


def extract_required_skills(job_description):
    return extract_skills(job_description)
