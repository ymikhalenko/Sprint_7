import pytest
import requests
from constants import COURIER_LOGIN_URL


ERROR_TEXT_COURIER_LOGIN_WITHOUT_REQUIRED_FIELDS = "Недостаточно данных для входа"
ERROR_TEXT_COURIER_LOGIN_WITH_WRONG_CREDS = "Учетная запись не найдена"


def test_courier_login(courier):
    url = COURIER_LOGIN_URL
    payload = {
        "login": courier.login,
        "password": courier.password,
    }

    response = requests.post(url, json=payload)

    assert response.status_code == 200

    body = response.json()
    assert "id" in body


@pytest.mark.parametrize("field", [
    ('login'),
    ('password'),
])
def test_courier_login_without_required_fields(courier, field):
    url = COURIER_LOGIN_URL
    payload = {
        "login": courier.login,
        "password": courier.password,
    }
    payload.pop(field, None)

    response = requests.post(url, json=payload)

    assert response.status_code == 400

    body = response.json()
    assert body["message"] == ERROR_TEXT_COURIER_LOGIN_WITHOUT_REQUIRED_FIELDS


def test_courier_login_with_wrong_cred(courier_data):
    url = COURIER_LOGIN_URL
    payload = {
        "login": courier_data.login,
        "password": courier_data.password,
    }

    response = requests.post(url, json=payload)

    assert response.status_code == 404

    body = response.json()
    assert body["message"] == ERROR_TEXT_COURIER_LOGIN_WITH_WRONG_CREDS
