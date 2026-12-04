import uuid

from sixar.exceptions.domain import (
    InvalidFirstNameError,
    InvalidLastNameError,
    InvalidUserLanguageError,
)


class User:
    def __init__(self, first_name, last_name, phone_number, language):
        if not isinstance(first_name, str) or not first_name.strip():
            raise InvalidFirstNameError
        if not isinstance(last_name, str) or not last_name.strip():
            raise InvalidLastNameError
        if language not in ("fa", "en"):
            raise InvalidUserLanguageError

        self.first_name = first_name.strip()
        self.last_name = last_name.strip()
        self.phone_number = phone_number
        self.id = str(uuid.uuid4())
        self.is_active = True
        self.language = language

    def activate(self):
        self.is_active = True

    def deactivate(self):
        self.is_active = False
