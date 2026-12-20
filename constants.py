from dotenv import load_dotenv
import os
from faker.providers import DynamicProvider

load_dotenv()
BASE_URL = os.getenv("BASE_URL")
COURIER_URL = BASE_URL + '/api/v1/courier'
COURIER_LOGIN_URL = COURIER_URL + '/login'
ORDERS_URL = BASE_URL + '/api/v1/orders'

ERROR_TEXT_CREATE_COURIER_DUPLICATE_LOGIN = 'Этот логин уже используется. Попробуйте другой.'
ERROR_TEXT_CREATE_COURIER_WITHOUT_REQUIRED_FIELDS = 'Недостаточно данных для создания учетной записи'
ERROR_TEXT_COURIER_LOGIN_WITHOUT_REQUIRED_FIELDS = "Недостаточно данных для входа"
ERROR_TEXT_COURIER_LOGIN_WITH_WRONG_CREDS = "Учетная запись не найдена"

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
