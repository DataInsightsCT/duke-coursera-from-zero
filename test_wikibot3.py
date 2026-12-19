from wikibot3 import scrape

def test_scrape():
    assert "Ensched" in scrape("Enschede", length=3)
    assert "Amsterdam" in scrape("Amsterdam", length=3)
    