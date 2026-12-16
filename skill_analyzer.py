
import re
from collections import Counter


# =====================================
# SKILL NORMALIZATION
# =====================================

def normalize_skill(skill):

    aliases = {
        "machine learning": "ml",
        "artificial intelligence": "ai",
        "generative ai": "genai",
        "google cloud platform": "gcp",
        "object oriented programming": "oop",
        "rest api": "rest",
        "rest apis": "rest",
        "scikit-learn": "sklearn",
        "c++": "cpp"
    }

    skill = str(skill).lower().strip()

    return aliases.get(skill, skill)


# =====================================
# EXTRACT JOB SKILLS
# =====================================

def extract_skills_from_job(job):

    raw_skills = job.get("skills", "")

    if isinstance(raw_skills, list):
        skills = raw_skills
    else:
        skills = re.split(r"[,;|]", str(raw_skills))

    return {
        normalize_skill(skill)
        for skill in skills
        if str(skill).strip()
    }


# =====================================
# ANALYZE SKILL GAPS
# =====================================

def analyze_skill_gaps(resume_skills, jobs):
    """
    Find missing skills and count how frequently
    they appear across job listings.
    """

    resume_skill_set = {
        normalize_skill(skill)
        for skill in resume_skills
        if str(skill).strip()
    }

    skill_frequency = Counter()

    for job in jobs:

        required_skills = extract_skills_from_job(job)

        missing_skills = required_skills - resume_skill_set

        # Count a skill only once per job
        for skill in missing_skills:
            skill_frequency[skill] += 1

    ranked_gaps = sorted(
        skill_frequency.items(),
        key=lambda item: (-item[1], item[0])
    )

    return [
        {
            "skill": skill,
            "job_count": count
        }
        for skill, count in ranked_gaps
    ]


# =====================================
# GENERATE LEARNING RECOMMENDATIONS
# =====================================

def generate_recommendations(skill_gaps):

    recommendations = {
        "python": "Practice Python programming, functions, OOP and problem solving.",
        "java": "Learn Java fundamentals, OOP, collections and exception handling.",
        "sql": "Practice SQL queries, joins, subqueries and database design.",
        "ml": "Study supervised learning, regression, classification and model evaluation.",
        "ai": "Learn AI fundamentals, machine learning and practical AI applications.",
        "genai": "Explore LLMs, prompt engineering, embeddings and RAG.",
        "gcp": "Practice Google Cloud services, IAM, storage and deployment.",
        "aws": "Learn AWS EC2, S3, IAM and basic cloud deployment.",
        "azure": "Explore Azure services, virtual machines and cloud fundamentals.",
        "docker": "Learn Docker images, containers and Dockerfile creation.",
        "kubernetes": "Study Kubernetes pods, deployments and services.",
        "rest": "Practice REST API concepts, HTTP methods and API testing.",
        "oop": "Practice classes, objects, inheritance and polymorphism.",
        "nlp": "Study text processing, tokenization and natural language applications.",
        "hadoop": "Learn distributed storage and processing with Hadoop.",
        "algorithms": "Practice searching, sorting and common data structures."
    }

    results = []

    for item in skill_gaps:

        skill = item["skill"]

        suggestion = recommendations.get(
            skill,
            f"Study {skill} fundamentals and build a small practical project."
        )

        results.append({
            "skill": skill,
            "job_count": item["job_count"],
            "recommendation": suggestion
        })

    return results


# =====================================
# DISPLAY SKILL GAP REPORT
# =====================================

def display_skill_report(skill_gaps, recommendations):

    print("\nSKILL GAP ANALYSIS")
    print("=" * 55)

    if not skill_gaps:
        print("Excellent! No missing skills found.")
        return

    print("\nMissing Skills and Job Demand")
    print("-" * 45)

    for index, item in enumerate(skill_gaps, start=1):

        print(
            f"{index}. {item['skill']} "
            f"- Required in {item['job_count']} job(s)"
        )

    print("\nLEARNING RECOMMENDATIONS")
    print("-" * 45)

    for index, item in enumerate(recommendations, start=1):

        print(f"\n{index}. {item['skill'].upper()}")

        print(
            "Job Demand:",
            item["job_count"],
            "job(s)"
        )

        print(
            "Recommendation:",
            item["recommendation"]
        )


# =====================================
# TEST THE SKILL ANALYZER
# =====================================

if __name__ == "__main__":

    print("AI JOB MATCH AGENT - SKILL ANALYZER")
    print("=" * 55)

    # Sample resume skills
    resume_skills = [
        "Python",
        "Java",
        "SQL",
        "Machine Learning",
        "Streamlit"
    ]

    # Sample job listings
    sample_jobs = [

        {
            "title": "Software Development Engineer Intern",
            "skills": (
                "Software Development, Core Java, Algorithms, "
                "Python, Object Oriented Programming, JSON, REST API"
            )
        },

        {
            "title": "Python Developer Intern",
            "skills": (
                "Python, SQL, Machine Learning, "
                "Streamlit, Data Analysis, REST API"
            )
        },

        {
            "title": "Cloud Engineer Trainee",
            "skills": (
                "AWS, Azure, Docker, Kubernetes, "
                "Google Cloud Platform, Python"
            )
        },

        {
            "title": "AI/ML Intern",
            "skills": (
                "Python, Machine Learning, NLP, "
                "Generative AI, SQL"
            )
        }
    ]

    print("\nAnalyzing job requirements...")

    skill_gaps = analyze_skill_gaps(
        resume_skills,
        sample_jobs
    )

    recommendations = generate_recommendations(
        skill_gaps
    )

    display_skill_report(
        skill_gaps,
        recommendations
    )

    print("\n" + "=" * 55)
    print("Skill Gap Analyzer test completed successfully!")
