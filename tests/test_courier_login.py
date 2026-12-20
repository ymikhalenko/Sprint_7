import pytest
import requests
import allure
from constants import COURIER_LOGIN_URL, ERROR_TEXT_COURIER_LOGIN_WITHOUT_REQUIRED_FIELDS, ERROR_TEXT_COURIER_LOGIN_WITH_WRONG_CREDS


class TestCourierLogin:
    @allure.title("Courier login with valid credentials")
    def test_courier_login(self, courier):
        url = COURIER_LOGIN_URL
        payload = {
            "login": courier.login,
            "password": courier.password,
        }

        with allure.step("Send POST request to courier login"):
            response = requests.post(url, json=payload)

        with allure.step("Verify POST request to courier login returned success"):
            assert response.status_code == 200
            body = response.json()
            assert "id" in body

    @allure.title("Courier login without required filed")
    @pytest.mark.parametrize("field", [
        ('login'),
        ('password'),
    ])
    def test_courier_login_without_required_fields(self, courier, field):
        url = COURIER_LOGIN_URL
        payload = {
            "login": courier.login,
            "password": courier.password,
        }
        payload.pop(field, None)

        with allure.step("Send POST request to courier login without required field"):
            response = requests.post(url, json=payload)

        with allure.step("Verify POST request to courier login without required field returned error"):
            assert response.status_code == 400
            body = response.json()
            assert body["message"] == ERROR_TEXT_COURIER_LOGIN_WITHOUT_REQUIRED_FIELDS

    @allure.title("Courier login with wrong creds")
    def test_courier_login_with_wrong_cred(self, courier_data):
        url = COURIER_LOGIN_URL
        payload = {
            "login": courier_data.login,
            "password": courier_data.password,
        }

        with allure.step("Send POST request to courier login with wrong creds"):
            response = requests.post(url, json=payload)

        with allure.step("Verify POST request to courier login with wrong creds returned error"):
            assert response.status_code == 404
            body = response.json()
            assert body["message"] == ERROR_TEXT_COURIER_LOGIN_WITH_WRONG_CREDS
