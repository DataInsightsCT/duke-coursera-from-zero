import wikipedia
import requests

# Configure Wikipedia API session
session = requests.Session()

session.headers.update({
    "User-Agent": "BartPythonLearning/1.0 (educational project)"
})

wikipedia.wikipedia.requests = session


def scrape(name):
    """Retrieve a three-sentence Wikipedia summary."""

    try:
        return wikipedia.summary(
            name,
            sentences=3,
            auto_suggest=False
        )

    except Exception as e:
        return f"Error: {type(e).__name__}: {e}"


# Test multiple cities
print(scrape("Amsterdam"))
print()
print(scrape("Enschede"))


print('Hello World!')



url = "https://en.wikipedia.org/w/api.php"

params = {"action": "query", "meta": "siteinfo", "format": "json"}

response = requests.get(
    url,
    params=params,
    headers={"User-Agent": "BartPythonLearning/1.0 (educational project)"},
    timeout=15,
)

print("HTTP status:", response.status_code)
print("Content type:", response.headers.get("Content-Type"))
print("Response URL:", response.url)
print("Response preview:", repr(response.text[:500]))


# import wikipedia
# import requests

# Configure a User-Agent for Wikipedia requests
session = requests.Session()

session.headers.update({"User-Agent": "BartPythonLearning/1.0 (educational project)"})

# Use the configured session for Wikipedia API requests
wikipedia.wikipedia.requests = session

# Request article summary
try:
    summary = wikipedia.summary("Amsterdam", sentences=3, auto_suggest=False)

    print(summary)

except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")







import wikipedia
import requests

def scrape(name):
    session = requests.Session()

    session.headers.update({
        "User-Agent": "BartPythonLearning/1.0 (educational project)"
    })

    wikipedia.wikipedia.requests = session

    try:
        summary = wikipedia.summary(
            name,
            sentences=3,
            auto_suggest=False
        )
        return summary

    except requests.exceptions.JSONDecodeError as e:
        print("Wikipedia returned invalid JSON.")
        print("Error:", e)

        # Test Wikipedia API directly
        response = session.get(
            "https://en.wikipedia.org/w/api.php",
            params={
                "action": "query",
                "prop": "extracts",
                "exintro": 1,
                "explaintext": 1,
                "titles": name,
                "format": "json"
            },
            timeout=15
        )

        print("HTTP status:", response.status_code)
        print("Content type:", response.headers.get("Content-Type"))
        print("Response preview:", repr(response.text[:500]))

        return None

    except Exception as e:
        print(f"Error: {type(e).__name__}: {e}")
        return None


print(scrape("Enschede"))
