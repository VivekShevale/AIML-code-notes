"""
Practice: Weather Report from a Real API
----------------------------------------
Problem: Using the free Open-Meteo API (no API key needed), fetch the CURRENT weather for
Ahmedabad, Pune and Mumbai, then print a small report table with simple advice:
- temperature >= 35 C  -> "stay hydrated"
- temperature <= 15 C  -> "wear a jacket"
- rain > 0 mm          -> "carry an umbrella"
- otherwise            -> "pleasant"
Also print the hottest city.

Skills used: GET with params, Session, timeout, raise_for_status, JSON parsing, error handling.
API docs: https://open-meteo.com/en/docs
Live data: the numbers change every run.
"""

import requests

API_URL = "https://api.open-meteo.com/v1/forecast"
CITIES = {
    "Ahmedabad": (23.02, 72.57),
    "Pune": (18.52, 73.86),
    "Mumbai": (19.08, 72.88),
}


def get_current_weather(session, lat, lon):
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m,precipitation",
        "timezone": "Asia/Kolkata",
    }
    r = session.get(API_URL, params=params, timeout=(5, 15))
    r.raise_for_status()
    return r.json()["current"]


def advice(weather):
    if weather["precipitation"] > 0:
        return "carry an umbrella"
    if weather["temperature_2m"] >= 35:
        return "stay hydrated"
    if weather["temperature_2m"] <= 15:
        return "wear a jacket"
    return "pleasant"


def main():
    results = {}
    with requests.Session() as session:
        for city, (lat, lon) in CITIES.items():
            try:
                results[city] = get_current_weather(session, lat, lon)
            except requests.HTTPError as e:
                print(f"{city}: API error {e.response.status_code}")

    if not results:
        print("No data received.")
        return

    print(f"{'City':10} {'Temp':>6} {'Humid':>6} {'Wind':>9}  Advice")
    print("-" * 50)
    for city, w in results.items():
        print(f"{city:10} {w['temperature_2m']:>5}C {w['relative_humidity_2m']:>5}% "
              f"{w['wind_speed_10m']:>5}km/h  {advice(w)}")
    hottest = max(results, key=lambda c: results[c]["temperature_2m"])
    print(f"\nHottest: {hottest} ({results[hottest]['temperature_2m']}C)")
    print("Updated at:", next(iter(results.values()))["time"])
    # e.g.
    # City         Temp  Humid      Wind  Advice
    # --------------------------------------------------
    # Ahmedabad   28.4C    38%   9.7km/h  pleasant
    # Pune        26.1C    45%   7.2km/h  pleasant
    # Mumbai      30.2C    62%  12.4km/h  pleasant
    #
    # Hottest: Mumbai (30.2C)
    # Updated at: 2026-12-11T14:30


if __name__ == "__main__":
    try:
        main()
    except (requests.ConnectionError, requests.Timeout):
        print("Network problem: check your internet connection and try again.")
