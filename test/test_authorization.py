from api.user_api import UserApi
from data import USER_NAME


class TestUserAuthorization:
    def test_authorize_registered_user_successfully(self, registered_user):
        response = UserApi.authorize_user(
            registered_user["email"],
            registered_user["password"],
        )
        body = response.json()

        assert response.status_code == 201
        assert body["user"]["email"] == registered_user["email"]
        assert body["user"]["name"] == USER_NAME
        assert body["user"]["admin"] is False
        assert body["token"]["access_token"]
