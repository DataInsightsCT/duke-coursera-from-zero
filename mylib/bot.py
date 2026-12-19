#import wikipedia

#def scrape(name="Amsterdam", length=3):
#    result = wikipedia.summary(name, sentences=length, auto_suggest=False)
#    return result


#    """Wikipedia scraping utilities."""

import requests
import wikipedia

# Configure HTTP session
wiki_session = requests.Session()

wiki_session.headers.update({
    "User-Agent": "BartPythonLearning/1.0 (educational project)"
})

wikipedia.wikipedia.requests = wiki_session


def scrape(name="Amsterdam", length=3):
    """Retrieve a Wikipedia article summary."""

    return wikipedia.summary(
        name,
        sentences=length,
        auto_suggest=False
    )