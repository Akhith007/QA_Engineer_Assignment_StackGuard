
import pytest
import requests

BASE_URL = "https://restful-booker.herokuapp.com"


@pytest.fixture
def api():
    return requests.Session()


@pytest.fixture
def booking_data():
    return {
        "firstname": "Akhil",
        "lastname": "Tester",
        "totalprice": 1500,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-10",
            "checkout": "2026-12-15"
        },
        "additionalneeds": "Breakfast"
    }


@pytest.fixture
def booking_id(api, booking_data):
    response = api.post(
        f"{BASE_URL}/booking",
        json=booking_data
    )

    assert response.status_code == 200, response.text

    booking_id = response.json()["bookingid"]

    yield booking_id

    # Clean up the test booking
    auth_response = api.post(
        f"{BASE_URL}/auth",
        json={
            "username": "admin",
            "password": "password123"
        }
    )

    if auth_response.status_code == 200:
        token = auth_response.json().get("token")

        if token:
            api.delete(
                f"{BASE_URL}/booking/{booking_id}",
                headers={"Cookie": f"token={token}"}
            )


@pytest.fixture
def auth_token(api):
    response = api.post(
        f"{BASE_URL}/auth",
        json={
            "username": "admin",
            "password": "password123"
        }
    )

    assert response.status_code == 200, response.text
    return response.json()["token"]


@pytest.fixture
def updated_booking_data():
    return {
        "firstname": "AkhilUpdated",
        "lastname": "QAEngineer",
        "totalprice": 2000,
        "depositpaid": False,
        "bookingdates": {
            "checkin": "2026-12-20",
            "checkout": "2026-12-25"
        },
        "additionalneeds": "Lunch"
    }
