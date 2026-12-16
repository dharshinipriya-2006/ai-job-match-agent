
import requests
import re
import time


# =====================================
# CONFIGURATION
# =====================================

API_URL = "https://mcp.youth4work.com/api/v1/public/tools/search_jobs"

SEARCH_KEYWORDS = [
    "Python",
    "Machine Learning",
    "Software Developer",
    "Cloud Computing",
    "Generative AI"
]

JOB_TYPES = [
    "internship",
    "full-time",
    "work-from-home"
]


# =====================================
# SEARCH JOBS
# =====================================

def search_jobs(query, job_type, page=1):
    """Search job opportunities using Youth4work API."""

    payload = {
        "query": query,
        "type": job_type,
        "page": page
    }

    try:
        response = requests.post(
            API_URL,
            json=payload,
            timeout=30
        )

        response.raise_for_status()

        data = response.json()

        return data.get("results", [])

    except requests.exceptions.Timeout:
        print(f"Timeout while searching: {query}")
        return []

    except requests.exceptions.RequestException as error:
        print(f"API error: {error}")
        return []

    except ValueError:
        print("Invalid JSON response.")
        return []


# =====================================
# REMOVE DUPLICATES
# =====================================

def remove_duplicates(jobs):
    """Remove duplicate job listings."""

    unique_jobs = []
    seen = set()

    for job in jobs:

        identifier = job.get("id") or job.get("url")

        if not identifier:
            continue

        if identifier not in seen:
            seen.add(identifier)
            unique_jobs.append(job)

    return unique_jobs


# =====================================
# EXPERIENCE FILTER
# =====================================

def is_entry_level(job):
    """Identify internship and fresher opportunities."""

    title = str(job.get("title", "")).lower().strip()

    job_type = str(job.get("type", "")).lower().strip()

    experience = str(
        job.get("experienceYears", "")
    ).lower().strip()

    # Exclude senior and experienced positions
    excluded_patterns = [
        r"\bsenior\b",
        r"\bsse\b",
        r"\blead\b",
        r"\bmanager\b",
        r"\bdirector\b",
        r"\bprincipal\b",
        r"\barchitect\b",
        r"\bstaff engineer\b",
        r"\bexperienced\b",
        r"\b(?:ii|iii|iv)\b"
    ]

    if any(
        re.search(pattern, title)
        for pattern in excluded_patterns
    ):
        return False

    # Accept internships
    if "intern" in job_type or "intern" in title:
        return True

    # Check stated experience
    numbers = re.findall(
        r"\d+(?:\.\d+)?",
        experience
    )

    if numbers:

        maximum_experience = max(
            float(number)
            for number in numbers
        )

        if maximum_experience > 1:
            return False

    # Identify fresher-friendly job titles
    entry_level_terms = [
        "fresher",
        "fresh graduate",
        "graduate trainee",
        "graduate engineer",
        "junior",
        "trainee",
        "entry level",
        "entry-level",
        "associate software engineer"
    ]

    if any(
        term in title
        for term in entry_level_terms
    ):
        return True

    # Unknown experience: do not assume the job is fresher-friendly
    if not experience or experience in [
        "not specified",
        "not available",
        "none"
    ]:
        return False

    return True


# =====================================
# TECHNICAL RELEVANCE FILTER
# =====================================

def is_relevant_job(job):
    """Keep jobs related to our target technical domains."""

    text = (
        str(job.get("title", "")) + " " +
        str(job.get("skills", ""))
    ).lower()

    relevant_keywords = [
        "python",
        "software",
        "developer",
        "programming",
        "machine learning",
        "artificial intelligence",
        "generative ai",
        "data science",
        "cloud",
        "java",
        "sql",
        "backend",
        "frontend",
        "full stack",
        "devops",
        "deep learning",
        "automation",
        "nlp"
    ]

    return any(
        keyword in text
        for keyword in relevant_keywords
    )


# =====================================
# FILTER JOBS
# =====================================

def filter_jobs(jobs):
    """Apply experience and technical relevance filters."""

    filtered_jobs = []

    for job in jobs:

        # Require a valid application URL
        if not job.get("url"):
            continue

        if not is_entry_level(job):
            continue

        if not is_relevant_job(job):
            continue

        filtered_jobs.append(job)

    return filtered_jobs


# =====================================
# SEARCH ALL CATEGORIES
# =====================================

def search_all_jobs():
    """Search all configured keywords and job types."""

    all_jobs = []

    total_searches = (
        len(SEARCH_KEYWORDS) * len(JOB_TYPES)
    )

    completed = 0

    print("\nAI JOB MATCH AGENT")
    print("=" * 50)
    print("Starting India-wide job search...")

    for keyword in SEARCH_KEYWORDS:

        for job_type in JOB_TYPES:

            completed += 1

            print(
                f"\n[{completed}/{total_searches}] "
                f"{keyword} | {job_type}"
            )

            jobs = search_jobs(
                query=keyword,
                job_type=job_type
            )

            all_jobs.extend(jobs)

            time.sleep(1)

    print("\nSearch completed.")

    unique_jobs = remove_duplicates(all_jobs)

    filtered_jobs = filter_jobs(unique_jobs)

    print("\nSEARCH SUMMARY")
    print("-" * 40)
    print("Raw jobs:", len(all_jobs))
    print("Unique jobs:", len(unique_jobs))
    print("Relevant fresher jobs:", len(filtered_jobs))

    return filtered_jobs


# =====================================
# DISPLAY RESULTS
# =====================================

def display_jobs(jobs):
    """Display matching job opportunities."""

    if not jobs:
        print("\nNo suitable entry-level jobs found.")
        return

    print("\nMATCHING JOB OPPORTUNITIES")
    print("=" * 55)

    for index, job in enumerate(jobs, start=1):

        print(f"\nJOB {index}")
        print("-" * 45)

        print(
            "Title:",
            job.get("title", "Not available")
        )

        print(
            "Company:",
            job.get("company", "Not available")
        )

        print(
            "Location:",
            job.get("city", "Not available")
        )

        print(
            "Job Type:",
            job.get("type", "Not available")
        )

        print(
            "Experience:",
            job.get("experienceYears", "Not specified")
        )

        print(
            "Skills:",
            job.get("skills", "Not specified")
        )

        print(
            "Salary:",
            job.get("salaryLakhsPerYear", "Not disclosed")
        )

        print(
            "Posted:",
            job.get("posted", "Not available")
        )

        print(
            "Apply:",
            job.get("url", "Not available")
        )


# =====================================
# MAIN PROGRAM
# =====================================

if __name__ == "__main__":

    jobs = search_all_jobs()

    display_jobs(jobs)

    print("\nAI Job Match Agent finished successfully!")


       