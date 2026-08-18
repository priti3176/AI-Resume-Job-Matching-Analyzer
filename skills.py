import re


# Common technical skills relevant to AI/ML,
# software development and data roles.

SKILLS = [
    "Python",
    "Java",
    "C++",
    "C",
    "JavaScript",
    "HTML",
    "CSS",

    "SQL",
    "MySQL",
    "MongoDB",
    "PostgreSQL",

    "Pandas",
    "NumPy",
    "Scikit-learn",
    "TensorFlow",
    "PyTorch",

    "Machine Learning",
    "Deep Learning",
    "Natural Language Processing",
    "Computer Vision",

    "Generative AI",
    "Large Language Models",
    "Google Gemini",
    "Gemini API",

    "Retrieval-Augmented Generation",
    "LangChain",
    "FAISS",
    "Chroma",
    "Embeddings",

    "FastAPI",
    "Flask",
    "REST APIs",

    "Streamlit",

    "Git",
    "GitHub",
    "Docker",

    "AWS",
    "Google Cloud",

    "Data Structures and Algorithms",
    "OOP",
    "Object-Oriented Programming",

    "Apriori",
    "FP-Growth",

    "Data Analysis",
    "Data Engineering",

    "Spring Boot",
    "Hibernate",
]


def normalize_text(text):
    """
    Convert text to lowercase for easier skill matching.
    """

    return text.lower()


def find_skills(text):
    """
    Find technical skills present in the given text.
    """

    text = normalize_text(text)

    found_skills = []

    for skill in SKILLS:

        pattern = re.escape(skill.lower())

        if re.search(
            r"(?<!\w)" + pattern + r"(?!\w)",
            text
        ):

            found_skills.append(skill)

    return found_skills


def get_skill_gap(resume_text, job_description):
    """
    Compare skills found in the resume and job description.
    """

    resume_skills = find_skills(resume_text)

    job_skills = find_skills(job_description)

    resume_set = {
        skill.lower()
        for skill in resume_skills
    }

    matching_skills = []

    missing_skills = []

    for skill in job_skills:

        if skill.lower() in resume_set:

            matching_skills.append(skill)

        else:

            missing_skills.append(skill)

    return (
        matching_skills,
        missing_skills,
        resume_skills,
        job_skills
    )