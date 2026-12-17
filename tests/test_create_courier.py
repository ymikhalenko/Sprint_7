import pytest
import requests
from constants import COURIER_URL


ERROR_TEXT_CREATE_COURIER_DUPLICATE_LOGIN = 'Этот логин уже используется. Попробуйте другой.'
ERROR_TEXT_CREATE_COURIER_WITHOUT_REQUIRED_FIELDS = 'Недостаточно данных для создания учетной записи'


def test_create_courier(courier_data):
    url = COURIER_URL
    payload = {
        "login": courier_data.login,
        "password": courier_data.password,
        "firstName": courier_data.firstName,
    }

    response = requests.post(url, json=payload)

    assert response.status_code == 201

    body = response.json()
    assert body["ok"]


def test_create_duplicate_courier(courier_data):
    url = COURIER_URL
    payload = {
        "login": courier_data.login,
        "password": courier_data.password,
        "firstName": courier_data.firstName,
    }

    requests.post(url, json=payload)
    response = requests.post(url, json=payload)

    assert response.status_code == 409

    body = response.json()
    assert body["message"] == ERROR_TEXT_CREATE_COURIER_DUPLICATE_LOGIN


@pytest.mark.parametrize("field", [
    ('login'),
    ('password'),
])
def test_create_courier_without_required_fields(courier_data, field):
    url = COURIER_URL
    payload = {
        "login": courier_data.login,
        "password": courier_data.password,
        "firstName": courier_data.firstName,
    }
    payload.pop(field, None)

    response = requests.post(url, json=payload)

    assert response.status_code == 400

    body = response.json()
    assert body["message"] == ERROR_TEXT_CREATE_COURIER_WITHOUT_REQUIRED_FIELDS
