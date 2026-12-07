"""HTTP API for the fresher job feed."""
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, Query

from jobfeed.feed import load, search

DATA_PATH = Path(__file__).resolve().parent / "data" / "jobs.json"
JOBS = load(DATA_PATH)

app = FastAPI(title="Job Feed API")


@app.get("/")
def root():
    return {"status": "ok", "endpoints": ["/jobs"]}


@app.get("/jobs")
def get_jobs(
    city: Optional[str] = Query(default=None),
    q: Optional[str] = Query(default=None),
    fresher_only: bool = Query(default=True),
):
    return search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
