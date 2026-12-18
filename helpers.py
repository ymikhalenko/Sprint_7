from dataclasses import dataclass
from faker import Faker
from constants import subway_provider


fake = Faker()
fake.add_provider(subway_provider)


@dataclass
class CourierCredentials:
    login: str
    password: str
    firstName: str
    id: int | None = None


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
