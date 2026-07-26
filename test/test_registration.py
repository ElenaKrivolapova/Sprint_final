from api.user_api import UserApi
from data import EXISTING_EMAIL_MESSAGE, PASSWORD, USER_NAME
from api.users import generate_email


class TestUserRegistration:
    def test_register_new_user_successfully(self):
        email = generate_email()

        response = UserApi.register_user(email, PASSWORD)
        body = response.json()

        assert response.status_code == 201
        assert body["user"]["email"] == email
        assert body["user"]["name"] == USER_NAME
        assert body["access_token"]["access_token"]

    def test_register_user_with_existing_email_returns_error(self, registered_user):
        response = UserApi.register_user(
            registered_user["email"],
            registered_user["password"],
        )
        body = response.json()

        assert response.status_code == 400
        assert body["statusCode"] == 400
        assert body["message"] == EXISTING_EMAIL_MESSAGE
