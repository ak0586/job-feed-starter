# job-feed-starter

A small Python job feed that cleans `data/jobs.json` (325 fictional posts) into a deduplicated, city-normalized fresher feed, paired with a FastAPI endpoint and a mobile-first static frontend.

## Setup

```bash
pip install -r requirements.txt
```

## Run Tests

```bash
pytest -q
```

All 6 tests pass (`tests/test_feed.py` is unchanged; `tests/test_search.py` covers `search()` and `GET /jobs`).

## Run the Feed Script (Python)

```bash
python -c "from jobfeed.feed import load, fresher_feed, search; jobs = load(); print('Fresher roles:', len(fresher_feed(jobs))); print(search(jobs, city='Pune', role_contains='analyst'))"
```

## Run the Backend Server (FastAPI)

```bash
uvicorn app:app --reload
```

- API endpoint: `http://127.0.0.1:8000/jobs?city=Pune&q=analyst` (optional `fresher_only=false`)
- Frontend UI (also served at root): `http://127.0.0.1:8000/`

## Run the Frontend (Static)

`index.html` fetches `data/jobs.json` directly with zero build step. To preview it without FastAPI:

```bash
python -m http.server 8080
```

Then open `http://127.0.0.1:8080/`.

See `ISSUE.md` and `NOTES.md` for what broke, what I changed, and design trade-offs.
