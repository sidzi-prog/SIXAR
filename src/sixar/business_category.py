import uuid

from sixar.exceptions.domain import (
    InvalidBusinessCategoryDescriptionError,
    InvalidBusinessCategoryIconError,
    InvalidBusinessCategoryNameError,
)


class BusinessCategory:
    def __init__(
        self, name_fa, name_en, description_fa=None, description_en=None, icon=None
    ):

        if not isinstance(name_fa, str) or not name_fa.strip():
            raise InvalidBusinessCategoryNameError
        if not isinstance(name_en, str) or not name_en.strip():
            raise InvalidBusinessCategoryNameError
        if description_fa is not None:
            if not isinstance(description_fa, str):
                raise InvalidBusinessCategoryDescriptionError
            description_fa = description_fa.strip() or None
        if description_en is not None:
            if not isinstance(description_en, str):
                raise InvalidBusinessCategoryDescriptionError
            description_en = description_en.strip() or None
        if icon is not None:
            if not isinstance(icon, str):
                raise InvalidBusinessCategoryIconError
            icon = icon.strip() or None
        self.name_fa = name_fa.strip()
        self.name_en = name_en.strip()
        self.description_fa = description_fa
        self.description_en = description_en
        self.id = str(uuid.uuid4())
        self.is_active = True
        self.icon = icon

    def activate(self):
        self.is_active = True

    def deactivate(self):
        self.is_active = False
