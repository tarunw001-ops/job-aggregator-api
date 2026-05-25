from fastapi import FastAPI
import requests
from concurrent.futures import ThreadPoolExecutor

app = FastAPI()

@app.get("/healthz")
def health():
    return {"status": "ok"}

GREENHOUSE_COMPANIES = [
    "stripe",
    "airbnb",
    "notion",
    "discord",
    "scale-ai"
]

def get_company_jobs(company, keywords):

    jobs=[]
    words=keywords.lower().split()

    try:
        url=f"https://boards-api.greenhouse.io/v1/boards/{company}/jobs"

        response=requests.get(url, timeout=5)

        if response.status_code != 200:
            print(f"{company} failed:", response.status_code)
            return []

        data=response.json()

        for job in data.get("jobs",[]):

            title=str(job.get("title","")).lower()

            if any(word in title for word in words):

                jobs.append({
                    "jobId":str(job.get("id","")),
                    "title":job.get("title",""),
                    "company":company,
                    "location":job.get(
                        "location",{}
                    ).get(
                        "name","Unknown"
                    ),
                    "applyUrl":job.get(
                        "absolute_url",""
                    )
                })

    except Exception as e:
        print(f"Error for {company}: {e}")
        return []

    return jobs


@app.get("/jobs/search")
def search_jobs(keywords: str = "software"):

    jobs=[]

    with ThreadPoolExecutor(max_workers=5) as executor:

        results=executor.map(
            lambda company:
            get_company_jobs(
                company,
                keywords
            ),
            GREENHOUSE_COMPANIES
        )

        for result in results:
            jobs.extend(result)

    return {
        "count":len(jobs),
        "jobs":jobs[:20]
    }
