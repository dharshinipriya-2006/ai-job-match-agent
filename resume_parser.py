
import re
from pypdf import PdfReader


TECHNICAL_SKILLS = [
    "Python", "Java", "C++", "SQL",
    "HTML", "CSS", "JavaScript",
    "Machine Learning", "Deep Learning",
    "Artificial Intelligence", "Generative AI",
    "Natural Language Processing",
    "Data Science", "Data Analysis",
    "Pandas", "NumPy", "Scikit-learn",
    "TensorFlow", "PyTorch", "Streamlit",
    "Flask", "FastAPI", "Google Cloud Platform",
    "GCP", "AWS", "Azure", "Docker",
    "Git", "GitHub", "MySQL", "MongoDB",
    "Power BI", "Tableau", "Prompt Engineering"
]


def extract_text(uploaded_file):
    """Extract text from an uploaded PDF."""

    reader = PdfReader(uploaded_file)

    extracted_text = []

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            extracted_text.append(page_text)

    return "\n".join(extracted_text)


def extract_skills(text):
    """Find technical skills in resume text."""

    found_skills = []

    for skill in TECHNICAL_SKILLS:

        pattern = (
            r"(?<![a-zA-Z0-9])"
            + re.escape(skill)
            + r"(?![a-zA-Z0-9])"
        )

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills


def parse_resume(uploaded_file):
    """Parse an uploaded resume."""

    text = extract_text(uploaded_file)

    if not text.strip():
        raise ValueError(
            "No readable text found. Please upload a text-based PDF."
        )

    skills = extract_skills(text)

    return {
        "raw_text": text,
        "skills": skills
    }
