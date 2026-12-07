# job-feed-starter

A small Python job feed that cleans `data/jobs.json` (325 fictional posts) into a deduplicated, city-normalized fresher feed, paired with a FastAPI endpoint and a mobile-first static frontend.

## Usage

- **Run tests:** `pip install -r requirements.txt && pytest -q` (all 6 tests pass; `tests/test_feed.py` is unchanged)
- **Run API & UI locally:** `uvicorn app:app --reload`
  - Frontend: `http://127.0.0.1:8000/`
  - JSON API: `http://127.0.0.1:8000/jobs?city=Pune&q=analyst`
- **Static frontend:** `index.html` reads `data/jobs.json` directly with zero build step.

See `ISSUE.md` and `NOTES.md` for details on the fixes and implementation choices.
