"""Show current weather and a five-day forecast from OpenWeatherMap."""

import os
from collections import defaultdict

import requests


CURRENT_WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"


def fetch_weather(city, api_key):
    params = {"q": city, "appid": api_key, "units": "metric"}
    current_response = requests.get(CURRENT_WEATHER_URL, params=params, timeout=15)
    current_response.raise_for_status()
    forecast_response = requests.get(FORECAST_URL, params=params, timeout=15)
    forecast_response.raise_for_status()
    return current_response.json(), forecast_response.json()


def show_weather(current, forecast):
    city = current["name"]
    conditions = current["weather"][0]["description"].capitalize()
    print(f"\nCurrent weather in {city}")
    print(f"Conditions: {conditions}")
    print(f"Temperature: {current['main']['temp']:.1f} C")
    print(f"Humidity: {current['main']['humidity']}%")

    daily_forecasts = defaultdict(list)
    for item in forecast["list"]:
        forecast_date = item["dt_txt"].split(" ")[0]
        daily_forecasts[forecast_date].append(item)

    print("\nFive-day forecast:")
    for forecast_date, entries in list(daily_forecasts.items())[:5]:
        temperatures = [entry["main"]["temp"] for entry in entries]
        description = entries[0]["weather"][0]["description"].capitalize()
        print(
            f"{forecast_date}: {description}, "
            f"{min(temperatures):.1f} to {max(temperatures):.1f} C"
        )


def main():
    api_key = os.environ.get("OPENWEATHER_API_KEY")
    if not api_key:
        print("Set the OPENWEATHER_API_KEY environment variable before running this app.")
        return

    city = input("City name: ").strip()
    if not city:
        print("Please enter a city name.")
        return

    try:
        current, forecast = fetch_weather(city, api_key)
    except requests.RequestException as error:
        print(f"Could not fetch weather data: {error}")
        return
    except (KeyError, IndexError, TypeError) as error:
        print(f"The weather service returned an unexpected response: {error}")
        return

    show_weather(current, forecast)


if __name__ == "__main__":
    main()
