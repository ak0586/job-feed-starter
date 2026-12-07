# Issues closed

1. **Bug:** Freshers were missing from the feed because `"0-2 yrs"` and `"1-3 years"` posts were judged on the highest number instead of the lowest, and city/duplicate cleaning was case-sensitive. I fixed `jobfeed/feed.py` so all tests in `tests/` pass without editing `tests/test_feed.py`.
2. **Backend track:** I added `search(jobs, city=None, role_contains=None, fresher_only=True)` to `jobfeed/feed.py` and exposed it as `GET /jobs?city=Pune&q=analyst` in `app.py` using FastAPI, returning JSON sorted newest first.
3. **Frontend track:** I built a mobile-first page in `index.html` that displays the fresher feed from `data/jobs.json` with a city filter and a search box, and deployed it on Render.
4. **Notes:** In `NOTES.md`, I wrote what broke, what I changed, and what I threw away.
