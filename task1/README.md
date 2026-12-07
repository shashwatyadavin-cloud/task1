# Beginner Python Projects

Each project is a standalone command-line program. Run a script from this
folder with `python <script-name>.py` (or `py <script-name>.py` on Windows).

## Project 02: Calculator & Unit Converter

```text
python calculator_converter.py
```

Includes `+`, `-`, `*`, `/`, kilometer-to-mile, Celsius-to-Fahrenheit, and
currency conversion. Currency conversion asks for an exchange rate; it does
not fetch live rates.

## Project 03: Guessing Game & Word Counter

```text
python guessing_game_word_counter.py
```

Choose the number game or enter the path to a UTF-8 text file to count its
whitespace-separated words.

## Project 04: Personal Expense Tracker

```text
python expense_tracker.py
```

Expenses are stored in `expenses.csv` beside the script. Add records or view
saved expenses and totals by category.

## Project 05: Quotes Scraper

Install dependencies once:

```text
python -m pip install -r requirements.txt
```

Then run:

```text
python scrape_quotes.py
```

The script uses `requests` and BeautifulSoup to collect example quotes from
`quotes.toscrape.com` and save them to `quotes.txt`. It needs an internet
connection.

## Weather App

Create an API key in OpenWeatherMap, then set it in the environment. In
PowerShell, for the current terminal session:

```powershell
$env:OPENWEATHER_API_KEY = "your_api_key"
python weather_app.py
```

The app fetches current conditions and a five-day forecast in metric units.
Keep the API key private; do not put it in the source code.
