import pytest
import requests
from constants import ORDERS_URL


def test_get_orders(courier_loggedin):
    url = ORDERS_URL
    query_params = {
        "courierId": courier_loggedin.id,
    }

    response = requests.get(url, params=query_params)

    assert response.status_code == 200

    body = response.json()
    assert "orders" in body
