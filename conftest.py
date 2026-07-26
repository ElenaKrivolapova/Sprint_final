import pytest

from api.listing_api import ListingApi
from api.user_api import UserApi
from data import IMAGE_PATH, LISTING_DATA, PASSWORD
from api.users import generate_email


@pytest.fixture
def registered_user() -> dict:
    email = generate_email()
    response = UserApi.register_user(email, PASSWORD)
    assert response.status_code == 201
    return {"email": email, "password": PASSWORD}


@pytest.fixture
def authorized_user() -> dict:
    email = generate_email()
    registration_response = UserApi.register_user(email, PASSWORD)
    assert registration_response.status_code == 201

    authorization_response = UserApi.authorize_user(email, PASSWORD)
    assert authorization_response.status_code == 201
    authorization_body = authorization_response.json()

    return {
        "email": email,
        "password": PASSWORD,
        "user_id": authorization_body["user"]["id"],
        "token": authorization_body["token"]["access_token"],
    }


@pytest.fixture
def created_listing(authorized_user: dict) -> dict:
    response = ListingApi.create_listing(
        authorized_user["token"],
        LISTING_DATA.copy(),
        IMAGE_PATH,
    )
    assert response.status_code == 201
    return {
        "user": authorized_user,
        "listing": response.json(),
    }


@pytest.fixture
def listing_and_another_user(created_listing: dict) -> dict:
    second_email = generate_email()
    registration_response = UserApi.register_user(second_email, PASSWORD)
    assert registration_response.status_code == 201

    authorization_response = UserApi.authorize_user(second_email, PASSWORD)
    assert authorization_response.status_code == 201

    return {
        "listing": created_listing["listing"],
        "owner": created_listing["user"],
        "another_user_token": authorization_response.json()["token"]["access_token"],
    }
