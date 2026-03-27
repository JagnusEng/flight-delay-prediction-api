from fastapi.testclient import TestClient

from app.main import app

# Create a test client that can send fake HTTP requests to our API
client = TestClient(app)


def test_health_check():
    """
    Test that the health endpoint works.
    """
    response = client.get("/health")

    # The API should respond successfully
    assert response.status_code == 200

    # The response body should contain status = ok
    assert response.json() == {"status": "ok"}


def test_predict_valid_request():
    """
    Test that a valid prediction request succeeds.
    """
    payload = {
        "airline": "AA",
        "origin": "JFK",
        "destination": "MIA",
        "month": 3,
        "day_of_month": 15,
        "day_of_week": 5,
        "scheduled_departure_time": "14:30",
        "distance": 1090,
        "cancelled": False,
        "diverted": False,
        "scheduled_elapsed_time": 180,
        "flight_number": 245
    }

    response = client.post("/predict", json=payload)

    # Expect success
    assert response.status_code == 200

    data = response.json()

    # Check that the expected keys exist
    assert "prediction" in data
    assert "delay_probability" in data


def test_predict_invalid_time_format():
    """
    Test that an invalid time string gets rejected.
    """
    payload = {
        "airline": "AA",
        "origin": "JFK",
        "destination": "MIA",
        "month": 3,
        "day_of_month": 15,
        "day_of_week": 5,
        "scheduled_departure_time": "1430",  # wrong format
        "distance": 1090,
        "cancelled": False,
        "diverted": False,
        "scheduled_elapsed_time": 180,
        "flight_number": 245
    }

    response = client.post("/predict", json=payload)

    # Bad input should fail validation
    assert response.status_code == 422


def test_predict_missing_required_field():
    """
    Test that missing required fields fail validation.
    """
    payload = {
        "airline": "AA",
        "destination": "MIA",
        "month": 3,
        "day_of_month": 15,
        "day_of_week": 5,
        "scheduled_departure_time": "14:30",
        "distance": 1090,
        "cancelled": False,
        "diverted": False,
        "scheduled_elapsed_time": 180
    }

    response = client.post("/predict", json=payload)

    # Missing 'origin' should trigger validation error
    assert response.status_code == 422