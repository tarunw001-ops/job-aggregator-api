from fastapi import FastAPI
import requests

app = FastAPI()

@app.get("/")
def home():
    return {
        "status":"running",
        "message":"Job Aggregator API Active"
    }


@app.get("/jobs/search")
def search_jobs(keywords:str):

    jobs=[]

    try:

        response=requests.get(
            "https://boards-api.greenhouse.io/v1/boards/openai/jobs"
        )

        data=response.json()

        for job in data.get("jobs",[]):

            if keywords.lower() in job["title"].lower():

                jobs.append({

                    "jobId":job["id"],
                    "title":job["title"],
                    "location":job["location"]["name"],
                    "applyUrl":job["absolute_url"]

                })

    except Exception as e:

        return {"error":str(e)}

    return {
        "count":len(jobs),
        "jobs":jobs
    }
