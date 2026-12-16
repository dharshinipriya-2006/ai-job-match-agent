
import requests


API_URL = (
    "https://mcp.youth4work.com/api/v1/public/tools/search_jobs"
)


def search_jobs(
    query,
    city="Chennai",
    job_type="internship",
    page=1
):
    """
    Search job opportunities using the Youth4work API.
    """

    payload = {
        "query": query,
        "city": city,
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

        jobs = data.get("results", [])

        return jobs

    except requests.exceptions.Timeout:
        print("Error: Job search request timed out.")
        return []

    except requests.exceptions.RequestException as error:
        print(f"API connection error: {error}")
        return []

    except ValueError:
        print("Error: Invalid JSON response from API.")
        return []


def remove_duplicates(jobs):
    """
    Remove duplicate job listings using job ID or URL.
    """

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


def display_jobs(jobs):
    """
    Display job details in the terminal.
    """

    if not jobs:
        print("No jobs found.")
        return

    for index, job in enumerate(jobs, start=1):

        print(f"\nJob {index}")
        print("-" * 40)

        print("Title:", job.get("title", "Not available"))
        print("Company:", job.get("company", "Not available"))
        print("City:", job.get("city", "Not available"))
        print("Type:", job.get("type", "Not available"))
        print("Skills:", job.get("skills", "Not available"))
        print("Salary:", job.get("salaryLakhsPerYear", "Not specified"))
        print("Posted:", job.get("posted", "Not available"))
        print("Apply:", job.get("url", "Not available"))


if __name__ == "__main__":

    print("Searching for Python internships in Chennai...")

    jobs = search_jobs(
        query="python",
        city="Chennai",
        job_type="internship",
        page=1
    )

    jobs = remove_duplicates(jobs)

    print(f"\nTotal jobs found: {len(jobs)}")

    display_jobs(jobs)

