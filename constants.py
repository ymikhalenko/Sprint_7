from dotenv import load_dotenv
import os

load_dotenv()
BASE_URL = os.getenv("BASE_URL")
COURIER_URL = BASE_URL + '/api/v1/courier'
COURIER_LOGIN_URL = COURIER_URL + '/login'
ORDERS_URL = BASE_URL + '/api/v1/orders'
