import pytest
import requests
import allure
from constants import COURIER_URL, ERROR_TEXT_CREATE_COURIER_DUPLICATE_LOGIN, ERROR_TEXT_CREATE_COURIER_WITHOUT_REQUIRED_FIELDS


class TestCreateCourier:
    @allure.title("Сreate courier with valid credentials")
    def test_create_courier(self, courier_data):
        url = COURIER_URL
        payload = {
            "login": courier_data.login,
            "password": courier_data.password,
            "firstName": courier_data.firstName,
        }

        with allure.step("Send POST request to create courier"):
            response = requests.post(url, json=payload)

        with allure.step("Verify POST request to create courier returned success"):
            assert response.status_code == 201
            body = response.json()
            assert body["ok"]

    @allure.title("Create duplicate courier retuens error")
    def test_create_duplicate_courier(self, courier_data):
        url = COURIER_URL
        payload = {
            "login": courier_data.login,
            "password": courier_data.password,
            "firstName": courier_data.firstName,
        }

        with allure.step("Send POST request to create courier"):
            requests.post(url, json=payload)
        with allure.step("Send POST request to create a duplicate courier"):
            response = requests.post(url, json=payload)

        with allure.step("Verify POST request to create a duplicate courier returned error"):
            assert response.status_code == 409
            body = response.json()
            assert body["message"] == ERROR_TEXT_CREATE_COURIER_DUPLICATE_LOGIN

    @allure.title("Сreate courier with absent required fileds returns error")
    @pytest.mark.parametrize("field", [
        ('login'),
        ('password'),
    ])
    def test_create_courier_without_required_fields(self, courier_data, field):
        url = COURIER_URL
        payload = {
            "login": courier_data.login,
            "password": courier_data.password,
            "firstName": courier_data.firstName,
        }
        payload.pop(field, None)

        with allure.step("Send POST request to create courier with absent required filed"):
            response = requests.post(url, json=payload)

        with allure.step("Verify POST request to create a courier with absent required filed returned error"):
            assert response.status_code == 400
            body = response.json()
            assert body["message"] == ERROR_TEXT_CREATE_COURIER_WITHOUT_REQUIRED_FIELDS
