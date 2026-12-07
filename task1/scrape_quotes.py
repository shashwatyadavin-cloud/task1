"""Scrape example quotes and save them to quotes.txt."""

from pathlib import Path

import requests
from bs4 import BeautifulSoup


QUOTES_URL = "https://quotes.toscrape.com/"
OUTPUT_PATH = Path(__file__).with_name("quotes.txt")


def fetch_quotes(url=QUOTES_URL):
    response = requests.get(url, timeout=15)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    quotes = []

    for quote_block in soup.select(".quote"):
        quote_text = quote_block.select_one(".text")
        author = quote_block.select_one(".author")
        if quote_text and author:
            quotes.append(f"{quote_text.get_text(strip=True)} - {author.get_text(strip=True)}")

    if not quotes:
        raise ValueError("No quotes were found; the page layout may have changed.")
    return quotes


def main():
    try:
        quotes = fetch_quotes()
        OUTPUT_PATH.write_text("\n".join(quotes) + "\n", encoding="utf-8")
    except requests.RequestException as error:
        print(f"Could not fetch quotes: {error}")
        return
    except ValueError as error:
        print(f"Could not parse quotes: {error}")
        return

    print(f"Saved {len(quotes)} quotes to {OUTPUT_PATH}.")


if __name__ == "__main__":
    main()
