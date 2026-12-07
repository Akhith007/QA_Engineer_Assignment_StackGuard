
from conftest import BASE_URL


def test_create_booking(api, booking_data):
    response = api.post(
        f"{BASE_URL}/booking",
        json=booking_data
    )

    assert response.status_code == 200

    data = response.json()

    assert "bookingid" in data
    assert data["booking"]["firstname"] == "Akhil"


def test_read_booking(api, booking_id):
    response = api.get(
        f"{BASE_URL}/booking/{booking_id}"
    )

    assert response.status_code == 200
    assert response.json()["firstname"] == "Akhil"


def test_update_booking(
    api, booking_id, auth_token, updated_booking_data
):
    response = api.put(
        f"{BASE_URL}/booking/{booking_id}",
        json=updated_booking_data,
        headers={"Cookie": f"token={auth_token}"}
    )

    assert response.status_code == 200
    assert response.json()["firstname"] == "AkhilUpdated"
    assert response.json()["totalprice"] == 2000


def test_partial_update_booking(api, booking_id, auth_token):
    response = api.patch(
        f"{BASE_URL}/booking/{booking_id}",
        json={"firstname": "PartialUpdate"},
        headers={"Cookie": f"token={auth_token}"}
    )

    assert response.status_code == 200
    assert response.json()["firstname"] == "PartialUpdate"


def test_delete_booking(api, booking_id, auth_token):
    response = api.delete(
        f"{BASE_URL}/booking/{booking_id}",
        headers={"Cookie": f"token={auth_token}"}
    )

    assert response.status_code == 201

    verify_response = api.get(
        f"{BASE_URL}/booking/{booking_id}"
    )

    assert verify_response.status_code == 404


def test_read_nonexistent_booking(api):
    response = api.get(
        f"{BASE_URL}/booking/999999999"
    )

    assert response.status_code == 404


def test_update_booking_without_token(
    api, booking_id, updated_booking_data
):
    response = api.put(
        f"{BASE_URL}/booking/{booking_id}",
        json=updated_booking_data
    )

    assert response.status_code == 403


def test_delete_booking_without_token(api, booking_id):
    response = api.delete(
        f"{BASE_URL}/booking/{booking_id}"
    )

    assert response.status_code == 403


def test_authentication_with_invalid_credentials(api):
    response = api.post(
        f"{BASE_URL}/auth",
        json={
            "username": "wrong_user",
            "password": "wrong_password"
        }
    )

    assert response.status_code == 200
    assert response.json()["reason"] == "Bad credentials"


def test_get_all_booking_ids(api):
    response = api.get(f"{BASE_URL}/booking")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
