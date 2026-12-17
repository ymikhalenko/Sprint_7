import pytest
import requests
from constants import ORDERS_URL


@pytest.mark.parametrize("color", [
    ('BLACK'),
    ('GRAY'),
    (None),
])
def test_create_order(order_data, color):
    url = ORDERS_URL
    payload = {
        "firstName": order_data.firstName,
        "lastName": order_data.lastName,
        "address": order_data.address,
        "metroStation": order_data.metroStation,
        "phone": order_data.phone,
        "rentTime": order_data.rentTime,
        "deliveryDate": order_data.deliveryDate,
        "comment": order_data.comment,
        "color": order_data.color
    }

    response = requests.post(url, json=payload)

    assert response.status_code == 201

    body = response.json()
    assert body["track"]
