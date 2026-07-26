from api.listing_api import ListingApi
from data import DELETE_SUCCESS_MESSAGE


class TestListingDeletion:
    def test_delete_listing_successfully(self, created_listing):
        listing = created_listing["listing"]
        token = created_listing["user"]["token"]

        response = ListingApi.delete_listing(token, listing["id"])
        body = response.json()

        assert response.status_code == 200
        assert body["message"] == DELETE_SUCCESS_MESSAGE
