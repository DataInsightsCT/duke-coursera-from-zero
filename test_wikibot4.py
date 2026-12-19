from wikibot3 import scrape, cli
from click.testing import CliRunner


def test_scrape():
    assert "Enschede" in scrape("Enschede", length=3)
    assert "Amsterdam" in scrape("Amsterdam", length=3)


def test_wikibot3():
    runner = CliRunner()
    result = runner.invoke(cli, ["--name", "Utrecht"])
    assert result.exit_code == 0, result.output
    assert "Utrecht" in result.output
