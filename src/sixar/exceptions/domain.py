from abc import ABC, abstractmethod


class DomainError(Exception, ABC):
    def __new__(cls, *args):
        if cls.__abstractmethods__:
            raise TypeError

        return Exception.__new__(cls, *args)

    @classmethod
    @abstractmethod
    def get_code(cls): ...


class InvalidBusinessNameError(DomainError):
    @classmethod
    def get_code(cls):
        return "invalid_business_name"


class InvalidBusinessTypeError(DomainError):
    @classmethod
    def get_code(cls):
        return "invalid_business_type"


class InvalidFirstNameError(DomainError):
    @classmethod
    def get_code(cls):
        return "invalid_first_name"


class InvalidLastNameError(DomainError):
    @classmethod
    def get_code(cls):
        return "invalid_last_name"


class InvalidUserLanguageError(DomainError):
    @classmethod
    def get_code(cls):
        return "invalid_user_language"


class InvalidPhoneNumberError(DomainError):
    @classmethod
    def get_code(cls):
        return "invalid_phone_number"


class InvalidBusinessCategoryNameError(DomainError):
    @classmethod
    def get_code(cls):
        return "invalid_business_category_name"


class InvalidBusinessCategoryDescriptionError(DomainError):
    @classmethod
    def get_code(cls):
        return "invalid_business_category_description"


class InvalidBusinessCategoryIconError(DomainError):
    @classmethod
    def get_code(cls):
        return "invalid_business_category_icon"
