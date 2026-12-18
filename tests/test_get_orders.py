import pytest
import requests
import allure
from constants import ORDERS_URL


class TestGetOrders:
    @allure.title("Get orders")
    def test_get_orders(self, courier_loggedin):
        url = ORDERS_URL
        query_params = {
            "courierId": courier_loggedin.id,
        }

        with allure.step("Send GET request to get orders"):
            response = requests.get(url, params=query_params)

        with allure.step("Verify GET request to get orders returned success"):
            assert response.status_code == 200
            body = response.json()
            assert "orders" in body
