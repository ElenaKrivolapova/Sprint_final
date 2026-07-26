from api.listing_api import ListingApi
from data import UPDATED_PRICE


class TestListingUpdate:
    def test_update_listing_price_successfully(self, created_listing):
        listing = created_listing["listing"]
        token = created_listing["user"]["token"]
        update_data = {
            "name": listing["name"],
            "category": listing["category"],
            "condition": listing["condition"],
            "city": listing["city"],
            "description": listing["description"],
            "price": UPDATED_PRICE,
            "img1": listing["img1"],
            "img2": listing["img2"],
            "img3": listing["img3"],
        }

        response = ListingApi.update_listing(token, listing["id"], update_data)
        body = response.json()

        assert response.status_code == 200
        assert body["id"] == listing["id"]
        assert body["price"] == int(UPDATED_PRICE)
        assert body["owner"] == listing["owner"]
        assert body["updatedAt"] != listing["updatedAt"]

    def test_update_another_users_listing_returns_error(
        self,
        listing_and_another_user,
    ):
        listing = listing_and_another_user["listing"]
        update_data = {
            "name": listing["name"],
            "category": listing["category"],
            "condition": listing["condition"],
            "city": listing["city"],
            "description": listing["description"],
            "price": UPDATED_PRICE,
            "img1": listing["img1"],
            "img2": listing["img2"],
            "img3": listing["img3"],
        }

        response = ListingApi.update_listing(
            listing_and_another_user["another_user_token"],
            listing["id"],
            update_data,
        )
        response_body = response.json()

        assert response.status_code == 401
        assert response_body["message"] == (
            "Оффер не найден или у вас нет прав на его редактирование"
        )
        assert response_body["error"] == "Unauthorized"
        assert response_body["statusCode"] == 401
