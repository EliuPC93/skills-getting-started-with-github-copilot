import pytest
from fastapi.testclient import TestClient

from src.app import app, expressions


client = TestClient(app)


def test_random_expression_has_learning_details():
    response = client.get("/expressions/random")

    assert response.status_code == 200
    assert response.json() in expressions
    assert response.headers["cache-control"] == "no-store"
    for field in (
        "id", "language", "language_code", "expression",
        "meaning", "explanation", "severity",
    ):
        assert response.json()[field].strip()


@pytest.mark.parametrize("previous", expressions, ids=lambda entry: entry["id"])
def test_previous_expression_language_is_excluded(previous, monkeypatch):
    def check_candidates(candidates):
        assert candidates
        assert all(entry["language"] != previous["language"] for entry in candidates)
        return candidates[0]

    monkeypatch.setattr("src.app.choice", check_candidates)

    response = client.get("/expressions/random", params={"previous": previous["id"]})

    assert response.status_code == 200
    assert response.json()["language"] != previous["language"]


def test_unknown_previous_expression_is_ignored(monkeypatch):
    def check_candidates(candidates):
        assert candidates == expressions
        return candidates[0]

    monkeypatch.setattr("src.app.choice", check_candidates)

    response = client.get("/expressions/random", params={"previous": "unknown"})

    assert response.status_code == 200
    assert response.json() == expressions[0]


def test_catalog_is_multilingual_and_has_unique_ids():
    assert len({entry["language"] for entry in expressions}) > 1
    assert len({entry["id"] for entry in expressions}) == len(expressions)
    assert all(entry["severity"] in {"Mild", "Moderate", "Strong"} for entry in expressions)


def test_home_serves_generator():
    response = client.get("/")

    assert response.status_code == 200
    assert "Multilingual Bad Words Generator" in response.text
    assert 'id="generate"' in response.text


def test_existing_activities_endpoint_is_preserved():
    response = client.get("/activities")

    assert response.status_code == 200
    assert "Chess Club" in response.json()
