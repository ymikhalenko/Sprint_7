import pytest
import requests
from dataclasses import dataclass
from faker import Faker
from faker.providers import DynamicProvider
from constants import COURIER_URL, COURIER_LOGIN_URL


subway_provider = DynamicProvider(
    provider_name="subway_station",
    elements=[
        "Nevsky Prospekt",
        "Admiralteyskaya",
        "Ploshchad Vosstaniya",
        "Tekhnologichesky Institut",
        "Chernyshevskaya",
        "Vasileostrovskaya",
    ],
)


fake = Faker()
fake.add_provider(subway_provider)


@dataclass
class CourierCredentials:
    login: str
    password: str
    firstName: str
    id: int | None = None


@pytest.fixture
def courier_data() -> CourierCredentials:
    return CourierCredentials(
        login=fake.user_name(),
        password=fake.password(
            length=12,
            special_chars=True,
            digits=True,
            upper_case=True,
            lower_case=True,
        ),
        firstName=fake.name(),
    )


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

    response = requests.delete(url, json=payload)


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


@dataclass
class OrderData:
    firstName: str
    lastName: str
    address: str
    metroStation: str
    phone: str
    rentTime: str
    deliveryDate: str
    comment: str
    color: list[str] | None = None


@pytest.fixture
def order_data() -> OrderData:
    return OrderData(
        firstName=fake.name(),
        lastName=fake.last_name(),
        address=fake.address(),
        metroStation=fake.subway_station(),
        phone=fake.phone_number(),
        rentTime=fake.random_int(min=1, max=30),
        deliveryDate=fake.future_date().isoformat(),  # up to +30 days
        comment=fake.sentence(nb_words=10),
        color=[fake.random_element(elements=("BLACK", "GRAY"))]
    )
