
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


SKILLS = [
    "python", "java", "c", "c++", "c#", "javascript",
    "typescript", "react", "angular", "node.js",
    "html", "css", "sql", "mysql", "postgresql",
    "mongodb", "firebase", "pandas", "numpy",
    "scikit-learn", "tensorflow", "pytorch",
    "machine learning", "deep learning", "artificial intelligence",
    "natural language processing", "nlp",
    "data analysis", "data science",
    "power bi", "tableau", "excel",
    "aws", "azure", "google cloud",
    "docker", "kubernetes", "git", "github",
    "linux", "networking", "cybersecurity",
    "rest api", "fastapi", "flask", "django",
    "streamlit", "html5", "bootstrap",
    "communication", "problem solving",
    "teamwork", "leadership",
    "embedded systems", "arduino", "esp32",
    "stm32", "matlab", "autocad",
    "internet of things", "iot",
    "can protocol", "automotive electronics"
]


def find_skills(text):

    text = text.lower()
    found_skills = []

    for skill in SKILLS:

        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill)

    return sorted(set(found_skills))


def calculate_similarity(job_description, resume_text):

    documents = [
        job_description.lower(),
        resume_text.lower()
    ]

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2),
        sublinear_tf=True
    )

    vectors = vectorizer.fit_transform(documents)

    score = cosine_similarity(
        vectors[0:1],
        vectors[1:2]
    )[0][0]

    return round(float(score) * 100, 2)


def analyze_match(job_description, resume_text):

    if not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    if not resume_text.strip():
        raise ValueError("Resume content cannot be empty.")

    similarity_score = calculate_similarity(
        job_description,
        resume_text
    )

    required_skills = find_skills(job_description)
    candidate_skills = find_skills(resume_text)

    matched_skills = sorted(
        set(required_skills) & set(candidate_skills)
    )

    missing_skills = sorted(
        set(required_skills) - set(candidate_skills)
    )

    if required_skills:
        skill_match_percentage = round(
            len(matched_skills) / len(required_skills) * 100,
            2
        )
    else:
        skill_match_percentage = 0.0

    return {
        "similarity_score": similarity_score,
        "skill_match_percentage": skill_match_percentage,
        "required_skills": required_skills,
        "candidate_skills": candidate_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }
