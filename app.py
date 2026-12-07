"""HTTP API for the fresher job feed."""
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, Query
from fastapi.responses import FileResponse

from jobfeed.feed import load, search

ROOT_DIR = Path(__file__).resolve().parent
DATA_PATH = ROOT_DIR / "data" / "jobs.json"
INDEX_PATH = ROOT_DIR / "index.html"
JOBS = load(DATA_PATH)

app = FastAPI(title="Job Feed API")


@app.get("/")
def root():
    if INDEX_PATH.exists():
        return FileResponse(INDEX_PATH)
    return {"status": "ok", "endpoints": ["/jobs"]}


@app.get("/data/jobs.json")
def jobs_data():
    return FileResponse(DATA_PATH, media_type="application/json")


@app.get("/jobs")
def get_jobs(
    city: Optional[str] = Query(default=None),
    q: Optional[str] = Query(default=None),
    fresher_only: bool = Query(default=True),
):
    return search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
