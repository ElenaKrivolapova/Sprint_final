from uuid import uuid4


def generate_email() -> str:
    return f"qa_{uuid4().hex}@mail.ru"
