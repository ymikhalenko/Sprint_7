import pytest
import requests
import allure
from constants import ORDERS_URL
from helpers import order_data


class TestCreateOrder:
    @allure.title("Create valid order")
    @pytest.mark.parametrize("color", [
        ('BLACK'),
        ('GRAY'),
        (None),
    ])
    def test_create_order(self, color):
        url = ORDERS_URL
        data = order_data()
        payload = {
            "firstName": data.firstName,
            "lastName": data.lastName,
            "address": data.address,
            "metroStation": data.metroStation,
            "phone": data.phone,
            "rentTime": data.rentTime,
            "deliveryDate": data.deliveryDate,
            "comment": data.comment,
            "color": [color] if color else None
        }

        with allure.step("Send POST request to create order"):
            response = requests.post(url, json=payload)

        with allure.step("Verify POST request to courier login returned success"):
            assert response.status_code == 201
            body = response.json()
            assert body["track"]
