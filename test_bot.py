from mylib.bot import scrape


def test_scrape():
    assert "Enschede" in scrape("Enschede", length=3)
    assert "Amsterdam" in scrape("Amsterdam", length=3)
