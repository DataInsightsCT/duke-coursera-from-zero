import wikipedia
import requests

# Configure Wikipedia API session
session = requests.Session()

session.headers.update({"User-Agent": "BartPythonLearning/1.0 (educational project)"})

wikipedia.wikipedia.requests = session


def scrape(name):
    """Retrieve a three-sentence Wikipedia summary."""

    try:
        return wikipedia.summary(name, sentences=3, auto_suggest=False)

    except (
        requests.exceptions.RequestException,
        ValueError,
        wikipedia.exceptions.WikipediaException,
    ) as error:
        return f"Error: {type(error).__name__}: {error}"


# Test multiple cities
print(scrape("Amsterdam"))
print()
print(scrape("Enschede"))


print("Hello World!")
