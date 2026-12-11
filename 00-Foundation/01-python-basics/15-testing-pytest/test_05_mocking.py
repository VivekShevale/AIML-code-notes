"""
Topic: Mocking with monkeypatch
-------------------------------
Unit tests should not depend on things outside your code: real APIs, LLM calls,
databases, the clock, environment variables. Replace them with fakes ("mocks").

The built-in `monkeypatch` fixture changes things ONLY for one test and restores them after:

| Call                                           | Does                               |
|------------------------------------------------|------------------------------------|
| monkeypatch.setattr(module, "name", fake)      | replace a function/attribute       |
| monkeypatch.setenv("KEY", "value")             | set an environment variable        |
| monkeypatch.delenv("KEY", raising=False)       | remove an environment variable     |

Patch the name where it is LOOKED UP (weather.fetch_temperature), not where it was defined.
(unittest.mock.patch / MagicMock do the same job and are also common.)

Run:  pytest test_05_mocking.py -v
"""

import pytest

import weather


# 1. Replace the API call with a fake function
def test_hot_weather(monkeypatch):
    monkeypatch.setattr(weather, "fetch_temperature", lambda city: 40)
    assert weather.weather_advice("Ahmedabad") == "Ahmedabad: 40°C, stay hydrated"


@pytest.mark.parametrize("temp, word", [(5, "jacket"), (25, "pleasant"), (38, "hydrated")])
def test_advice_for_each_temperature(monkeypatch, temp, word):
    monkeypatch.setattr(weather, "fetch_temperature", lambda city: temp)
    assert word in weather.weather_advice("Pune")


# 2. Check HOW the fake was called
def test_city_is_passed_to_api(monkeypatch):
    calls = []

    def fake_fetch(city):
        calls.append(city)
        return 20

    monkeypatch.setattr(weather, "fetch_temperature", fake_fetch)
    weather.weather_advice("Delhi")
    assert calls == ["Delhi"]


# 3. Simulate an API failure
def test_api_failure_is_propagated(monkeypatch):
    def broken(city):
        raise ConnectionError("API down")

    monkeypatch.setattr(weather, "fetch_temperature", broken)
    with pytest.raises(ConnectionError, match="API down"):
        weather.weather_advice("Mumbai")


# 4. Environment variables
def test_model_name_from_env(monkeypatch):
    monkeypatch.setenv("MODEL_NAME", "claude-test")
    assert weather.get_model_name() == "claude-test"


def test_model_name_default(monkeypatch):
    monkeypatch.delenv("MODEL_NAME", raising=False)
    assert weather.get_model_name() == "default-model"
