import requests
from requests import Response

from urls import SIGNIN_URL, SIGNUP_URL


class UserApi:
    @staticmethod
    def register_user(email: str, password: str) -> Response:
        payload = {
            "email": email,
            "password": password,
            "submitPassword": password,
        }
        return requests.post(SIGNUP_URL, json=payload)

    @staticmethod
    def authorize_user(email: str, password: str) -> Response:
        payload = {
            "email": email,
            "password": password,
        }
        return requests.post(SIGNIN_URL, json=payload)
