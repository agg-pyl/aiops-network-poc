import os, requests
from dotenv import load_dotenv
load_dotenv()

AWX_URL = os.getenv("AWX_URL")
AWX_TOKEN = os.getenv("AWX_TOKEN")

def trigger_job(job_id):
    url = f"{AWX_URL}/api/v2/job_templates/{job_id}/launch/"
    headers = {"Authorization": f"Bearer {AWX_TOKEN}"}
    return requests.post(url, headers=headers)