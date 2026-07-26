from pathlib import Path

PASSWORD = "1234"
USER_NAME = "User"
EXISTING_EMAIL_MESSAGE = "Почта уже используется"
DELETE_SUCCESS_MESSAGE = "Объявление удалено успешно"

LISTING_DATA = {
    "name": "Короб",
    "category": "Хобби",
    "condition": "Новый",
    "city": "Москва",
    "description": "Описание",
    "price": "700",
}

UPDATED_PRICE = "7000"
IMAGE_PATH = Path(__file__).resolve().parent / "test_data" / "image.png"
