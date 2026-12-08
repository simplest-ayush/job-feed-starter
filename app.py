from pathlib import Path
from fastapi import FastAPI
from jobfeed.feed import load, search

app = FastAPI()
JOBS = load(Path(__file__).parent / "data" / "jobs.json")

@app.get("/jobs")
def jobs(city: str | None = None, q: str | None = None, fresher_only: bool = True):
    results = search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
    return {"count": len(results), "jobs": results}