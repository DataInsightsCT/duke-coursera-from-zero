"""Wikipedia scraper with Click command-line interface."""

import click
from mylib.bot import scrape

# import requests


@click.command()
@click.option(
    "--name", prompt="Wikipedia page to scrape", help="Wikipedia page to scrape."
)
@click.option("--length", default=3, type=int, help="Number of sentences to retrieve.")
def cli(name="Utrecht", length=3):
    result = scrape(name, length)
    click.echo(click.style(result, fg="green"))


if __name__ == "__main__":
    cli()
