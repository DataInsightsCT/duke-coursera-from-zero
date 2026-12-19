"""Wikipedia scraper with Click command-line interface."""

import click
import wikipedia
import requests

# Configure Wikipedia API session
session = requests.Session()
session.headers.update({"User-Agent": "BartPythonLearning/1.0 (educational project)"})

wikipedia.wikipedia.requests = session


def scrape(name="Amsterdam", length=3):
    """Retrieve a Wikipedia article summary."""
    result = wikipedia.summary(name, sentences=length, auto_suggest=False)
    return result


@click.command()
@click.option(
    "--name", prompt="Wikipedia page to scrape", help="Wikipedia page to scrape."
)
@click.option("--length", default=3, type=int, help="Number of sentences to retrieve.")
def cli(name, length):
    """Command-line interface for Wikipedia scraping."""
    result = scrape(name, length)
    click.echo(click.style(result, fg="green"))


if __name__ == "__main__":
    cli()  # pylint: disable=no-value-for-parameter
