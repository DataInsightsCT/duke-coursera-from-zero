"""Diagnose Wikipedia API connectivity in GitHub Actions."""

import requests


def test_wikipedia_connection():
    """Check Wikipedia API response."""

    url = "https://en.wikipedia.org/w/api.php"

    params = {
        "action": "query",
        "meta": "siteinfo",
        "format": "json"
    }

    headers = {
        "User-Agent": "BartPythonLearning/1.0 (educational project)"
    }

    response = requests.get(
        url,
        params=params,
        headers=headers,
        timeout=15
    )

    print("\nWikipedia API diagnostics:")
    print("HTTP status:", response.status_code)
    print("Content type:", response.headers.get("Content-Type"))
    print("Response preview:", repr(response.text[:300]))

    assert response.status_code == 200
    assert "application/json" in response.headers.get("Content-Type", "")
    assert "query" in response.json()