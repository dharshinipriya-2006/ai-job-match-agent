
import re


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


def extract_job_skills(job):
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


def match_job(resume_skills, job):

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
        len(matched) / len(job_skill_set) * 100,
        2
    )

    return {
        "match_percentage": percentage,
        "matched_skills": sorted(matched),
        "missing_skills": sorted(missing)
    }


def rank_jobs(resume_skills, jobs):

    results = []

    for job in jobs:
        match_data = match_job(resume_skills, job)

        results.append({
            "job": job,
            **match_data
        })

    return sorted(
        results,
        key=lambda item: item["match_percentage"],
        reverse=True
    )


def display_match_results(results):

    if not results:
        print("No jobs found.")
        return

    print("\nJOB MATCHING RESULTS")
    print("=" * 50)

    for index, result in enumerate(results, start=1):

        job = result["job"]

        print(f"\nJOB {index}")
        print("Title:", job.get("title", "Unknown"))
        print("Company:", job.get("company", "Unknown"))

        print(
            "Match:",
            str(result["match_percentage"]) + "%"
        )

        print(
            "Matched skills:",
            ", ".join(result["matched_skills"]) or "None"
        )

        print(
            "Missing skills:",
            ", ".join(result["missing_skills"]) or "None"
        )


if __name__ == "__main__":

    print("AI JOB MATCHING ENGINE")
    print("=" * 50)

    resume_skills = [
        "Python",
        "Java",
        "SQL",
        "Machine Learning",
        "Streamlit"
    ]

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

    results = rank_jobs(resume_skills, sample_jobs)

    display_match_results(results)

    print("\nJob Matching Engine test completed successfully!")
