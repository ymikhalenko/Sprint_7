import pytest
import requests
from dataclasses import dataclass
from faker import Faker
from constants import COURIER_URL, COURIER_LOGIN_URL
import helpers
from helpers import CourierCredentials


@pytest.fixture
def courier_data() -> CourierCredentials:
    data = helpers.courier_data()

    yield data

    url = COURIER_URL
    payload = {
        "login": data.login,
        "password": data.password,
        "firstName": data.firstName,
    }

    response = requests.delete(url, json=payload)


@pytest.fixture
def courier(courier_data) -> CourierCredentials:
    url = COURIER_URL
    payload = {
        "login": courier_data.login,
        "password": courier_data.password,
        "firstName": courier_data.firstName,
    }

    response = requests.post(url, json=payload)

    yield courier_data


@pytest.fixture
def courier_loggedin(courier) -> CourierCredentials:
    url = COURIER_LOGIN_URL
    payload = {
        "login": courier.login,
        "password": courier.password,
    }

    response = requests.post(url, json=payload)

    body = response.json()
    courier.id = body["id"]
    yield courier
