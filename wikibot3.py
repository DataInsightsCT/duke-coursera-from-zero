import wikipedia


def scrape(name="Amsterdam", length=3):
    result = wikipedia.summary(name, sentences=length, auto_suggest=False)
    return result


print(scrape())
