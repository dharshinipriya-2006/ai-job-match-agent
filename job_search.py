

import re


# =====================================
# SKILL NORMALIZATION
# =====================================

def normalize_skill(skill):
    """Convert skill names into a standard format."""

    skill = str(skill).lower().strip()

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

    return aliases.get(skill, skill)


# =====================================
# EXTRACT JOB SKILLS
# =====================================

def extract_job_skills(job):
    """Extract required skills from a job listing."""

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
# MATCH RESUME WITH ONE JOB
# =====================================

def match_job(resume_skills, job):
    """Calculate the skill match percentage."""

    resume_skill_set = {
        normalize_skill(skill)
        for skill in resume_skills
        if str(skill).strip()
    }

    job_skill_set = extract_job_skills(job)

    if not job_skill_set:
        return {
            "match_percentage": 0,
            "matched_skills": [],
            "missing_skills": []
        }

    matched = resume_skill_set.intersection(job_skill_set)

    missing = job_skill_set.difference(resume_skill_set)

    percentage = round(
        (len(matched) / len(job_skill_set)) * 100,
        2
    )

    return {
        "match_percentage": percentage,
        "matched_skills": sorted(matched),
        "missing_skills": sorted(missing)
    }


# =====================================
# RANK MULTIPLE JOBS
# =====================================

def rank_jobs(resume_skills, jobs):
    """Rank jobs based on their skill match."""

    results = []

    for job in jobs:

        match_data = match_job(resume_skills, job)

        results.append({
            "job": job,
            **match_data
        })

    results.sort(
        key=lambda item: item["match_percentage"],
        reverse=True
    )

    return results


# =====================================
# DISPLAY MATCH RESULTS
# =====================================

def display_match_results(results):

    if not results:
        print("No job listings available.")
        return

    print("\nJOB MATCHING RESULTS")
    print("=" * 55)

    for index, result in enumerate(results, start=1):

        job = result["job"]

        print(f"\nJOB {index}")
        print("-" * 45)

        print("Title:", job.get("title", "Not available"))
        print("Company:", job.get("company", "Not available"))

        print(
            "Match Percentage:",
            str(result["match_percentage"]) + "%"
        )

        print(
            "Matched Skills:",
            ", ".join(result["matched_skills"]) or "None"
        )

        print(
            "Missing Skills:",
            ", ".join(result["missing_skills"]) or "None"
        )


# =====================================
# TEST THE JOB MATCHING ENGINE
# =====================================

if __name__ == "__main__":

    print("AI JOB MATCHING ENGINE")
    print("=" * 55)

    # Sample resume skills for testing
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
            "company": "Hevo Data",
            "skills": (
                "Software Development, Core Java, Algorithms, "
                "Python, Object Oriented Programming, JSON, REST API"
            )
        },

        {
            "title": "Python Developer Intern",
            "company": "ABC Technologies",
            "skills": (
                "Python, SQL, Machine Learning, "
                "Streamlit, Data Analysis"
            )
        },

        {
            "title": "Cloud Engineer Trainee",
            "company": "XYZ Technologies",
            "skills": (
                "AWS, Azure, Docker, Kubernetes, "
                "Google Cloud Platform"
            )
        }
    ]

    print("\nAnalyzing sample job listings...")

    results = rank_jobs(
        resume_skills,
        sample_jobs
    )

    display_match_results(results)

    print("\n" + "=" * 55)
    print("Job Matching Engine test completed successfully!")
