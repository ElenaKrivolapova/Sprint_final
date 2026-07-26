from pathlib import Path

import requests
from requests import Response

from urls import CREATE_LISTING_URL, DELETE_LISTING_URL, UPDATE_LISTING_URL


class ListingApi:
    @staticmethod
    def create_listing(token: str, listing_data: dict, image_path: Path) -> Response:
        headers = {"Authorization": f"Bearer {token}"}
        with image_path.open("rb") as image:
            files = {"images": (image_path.name, image, "image/png")}
            return requests.post(
                CREATE_LISTING_URL,
                headers=headers,
                data=listing_data,
                files=files,
            )

    @staticmethod
    def update_listing(token: str, listing_id: int, listing_data: dict) -> Response:
        headers = {"Authorization": f"Bearer {token}"}
        multipart_fields = {
            key: (None, "null" if value is None else str(value))
            for key, value in listing_data.items()
        }
        return requests.patch(
            f"{UPDATE_LISTING_URL}/{listing_id}",
            headers=headers,
            files=multipart_fields,
        )

    @staticmethod
    def delete_listing(token: str, listing_id: int) -> Response:
        headers = {"Authorization": f"Bearer {token}"}
        return requests.delete(
            f"{DELETE_LISTING_URL}/{listing_id}",
            headers=headers,
        )
