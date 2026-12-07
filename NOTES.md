# Notes

- **What broke:** `normalize_city` missed aliases like `Bangalore` because it didn't lowercase before lookup; `min_years` grabbed `nums[-1]` (the max) instead of the smallest number, dropping `0-2 yrs` and `1-3 years`; `dedupe` matched raw case-sensitive strings and unnormalized cities, leaving duplicates with different casing or city aliases.
- **What I changed:** Lowercased and collapsed whitespace in `normalize_city`, used `min(int(n) for n in nums)` in `min_years`, and keyed `dedupe` on lowercased `(company, title)` plus `normalize_city(city)`.
- **Backend track:** Added `search(jobs, city=None, role_contains=None, fresher_only=True)` in `jobfeed/feed.py` (newest first by `posted_on`), exposed `GET /jobs` via FastAPI in `app.py`, and added tests in `tests/test_search.py`.
- **Frontend track:** Built a mobile-first static page in `index.html` that fetches `data/jobs.json`, runs the same city normalization, fresher filtering, and dedupe logic, and provides search, city dropdown/chips, and URL-synced filters (compatible with GitHub Pages, Vercel, Netlify, or FastAPI `/`).
- **What I threw away:** Dropped URL-based dedupe ideas (can collide on shared career URLs while `(company, title, normalized_city)` already catches `?utm_source=` copies) and skipped frontend build tooling/frameworks to keep `index.html` zero-build and deployable directly.
