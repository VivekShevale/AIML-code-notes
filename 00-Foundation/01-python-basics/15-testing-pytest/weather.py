"""Code under test: depends on an external API and an environment variable.

Tests must NOT call the real API (slow, needs internet, costs money, results change).
test_05_mocking.py replaces fetch_temperature with a fake using monkeypatch.
"""

import json
import os
import urllib.request


def fetch_temperature(city):
    """Calls a real web API (never called in tests)."""
    api_key = os.environ["WEATHER_API_KEY"]
    url = f"https://api.example.com/weather?city={city}&key={api_key}"
    with urllib.request.urlopen(url, timeout=5) as resp:
        return json.load(resp)["temp_c"]


def weather_advice(city):
    temp = fetch_temperature(city)
    if temp >= 35:
        return f"{city}: {temp}°C, stay hydrated"
    if temp <= 10:
        return f"{city}: {temp}°C, wear a jacket"
    return f"{city}: {temp}°C, pleasant"


def get_model_name():
    return os.getenv("MODEL_NAME", "default-model")
