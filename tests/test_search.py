from fastapi.testclient import TestClient

from app import app
from jobfeed.feed import load, search


def test_search_filters_and_sorts_newest_first():
    jobs = [
        {
            "id": "1",
            "title": "Data Analyst",
            "company": "Acme",
            "city": "PUNE",
            "experience": "0-2 yrs",
            "posted_on": "2026-11-10",
        },
        {
            "id": "2",
            "title": "Senior Data Analyst",
            "company": "Beta",
            "city": "Pune",
            "experience": "3-5 years",
            "posted_on": "2026-11-25",
        },
        {
            "id": "3",
            "title": "Junior Data Analyst",
            "company": "Gamma",
            "city": "pune",
            "experience": "Fresher",
            "posted_on": "2026-11-20",
        },
        {
            "id": "4",
            "title": "Backend Engineer",
            "company": "Delta",
            "city": "bangalore",
            "experience": "1-3 years",
            "posted_on": "2026-11-22",
        },
    ]

    pune_analysts = search(jobs, city="Pune", role_contains="analyst")
    assert [j["id"] for j in pune_analysts] == ["3", "1"]
    assert all(j["city"] == "Pune" for j in pune_analysts)

    all_pune_analysts = search(jobs, city="pune", role_contains="ANALYST", fresher_only=False)
    assert [j["id"] for j in all_pune_analysts] == ["2", "3", "1"]

    blr = search(jobs, city="Bangalore")
    assert [j["id"] for j in blr] == ["4"]
    assert blr[0]["city"] == "Bengaluru"


def test_search_on_real_dataset():
    jobs = load()
    results = search(jobs, city="Pune", role_contains="analyst")
    assert len(results) > 0
    assert all(j["city"] == "Pune" for j in results)
    assert all("analyst" in j["title"].lower() for j in results)
    dates = [j["posted_on"] for j in results]
    assert dates == sorted(dates, reverse=True)


def test_get_jobs_endpoint():
    client = TestClient(app)
    resp = client.get("/jobs", params={"city": "Pune", "q": "analyst"})
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, list)
    assert len(data) > 0
    assert all(j["city"] == "Pune" for j in data)
    assert all("analyst" in j["title"].lower() for j in data)
    dates = [j["posted_on"] for j in data]
    assert dates == sorted(dates, reverse=True)
