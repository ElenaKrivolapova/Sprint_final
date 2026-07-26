from api.listing_api import ListingApi
from data import IMAGE_PATH, LISTING_DATA


class TestListingCreation:
    def test_create_listing_successfully(self, authorized_user):
        response = ListingApi.create_listing(
            authorized_user["token"],
            LISTING_DATA.copy(),
            IMAGE_PATH,
        )
        body = response.json()

        assert response.status_code == 201
        assert body["name"] == LISTING_DATA["name"]
        assert body["category"] == LISTING_DATA["category"]
        assert body["condition"] == LISTING_DATA["condition"]
        assert body["city"] == LISTING_DATA["city"]
        assert body["description"] == LISTING_DATA["description"]
        assert body["price"] == int(LISTING_DATA["price"])
        assert body["owner"] == authorized_user["user_id"]
        assert body["id"]
        assert body["img1"]
