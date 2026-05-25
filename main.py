from fastapi import FastAPI
import requests

app = FastAPI()

@app.get("/")
def home():
    return {
        "status": "running",
        "message": "Job Aggregator API Active"
    }


GREENHOUSE_COMPANIES = [
    "stripe",
    "airbnb",
    "notion",
    "discord",
    "scale-ai"
]


@app.get("/jobs/search")
def search_jobs(keywords: str):

    jobs = []

    for company in GREENHOUSE_COMPANIES:

        try:

            url = f"https://boards-api.greenhouse.io/v1/boards/{company}/jobs"

            response = requests.get(url)

            if response.status_code != 200:
                continue

            data = response.json()

            for job in data.get("jobs", []):

                title = job.get("title", "")

                if keywords.lower() in title.lower():

                    jobs.append({

                        "jobId": str(job.get("id")),

                        "title": title,

                        "company": company,

                        "location": job.get(
                            "location", {}
                        ).get(
                            "name",
                            "Unknown"
                        ),

                        "applyUrl": job.get(
                            "absolute_url",
                            ""
                        )

                    })

        except Exception:
            continue

    return {
        "count": len(jobs),
        "jobs": jobs
    }
