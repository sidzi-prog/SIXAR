import pytest

from sixar.exceptions.domain import (
    DomainError,
    InvalidBusinessCategoryDescriptionError,
    InvalidBusinessCategoryIconError,
    InvalidBusinessCategoryNameError,
    InvalidBusinessNameError,
    InvalidBusinessTypeError,
    InvalidFirstNameError,
    InvalidLastNameError,
    InvalidPhoneNumberError,
    InvalidUserLanguageError,
)


def test_invalid_business_name_error_code():
    assert InvalidBusinessNameError.get_code() == "invalid_business_name"


def test_invalid_business_name_error_code_from_instance():
    error = InvalidBusinessNameError()
    assert error.get_code() == "invalid_business_name"


def test_invalid_business_type_error_code():
    assert InvalidBusinessTypeError.get_code() == "invalid_business_type"


def test_invalid_business_type_error_code_from_instance():
    error = InvalidBusinessTypeError()
    assert error.get_code() == "invalid_business_type"


def test_invalid_first_name_error_code():
    assert InvalidFirstNameError.get_code() == "invalid_first_name"


def test_invalid_last_name_error_code():
    assert InvalidLastNameError.get_code() == "invalid_last_name"


def test_invalid_first_name_error_code_from_instance():
    error = InvalidFirstNameError()
    assert error.get_code() == "invalid_first_name"


def test_invalid_last_name_error_code_from_instance():
    error = InvalidLastNameError()
    assert error.get_code() == "invalid_last_name"


def test_invalid_user_language_error_code():
    assert InvalidUserLanguageError.get_code() == "invalid_user_language"


def test_invalid_user_language_error_code_from_instance():
    error = InvalidUserLanguageError()
    assert error.get_code() == "invalid_user_language"


def test_error_codes_are_unique():
    error1 = InvalidBusinessNameError.get_code()
    error2 = InvalidBusinessTypeError.get_code()
    error3 = InvalidFirstNameError.get_code()
    error4 = InvalidUserLanguageError.get_code()
    error5 = InvalidLastNameError.get_code()
    error6 = InvalidBusinessCategoryNameError.get_code()
    error7 = InvalidBusinessCategoryDescriptionError.get_code()
    error8 = InvalidBusinessCategoryIconError.get_code()
    error9 = InvalidPhoneNumberError.get_code()
    error_codes = {
        error1,
        error2,
        error3,
        error4,
        error5,
        error6,
        error7,
        error8,
        error9,
    }
    assert len(error_codes) == 9


def test_abstract_domain_error_class():
    with pytest.raises(TypeError):
        DomainError()


def test_subclass_from_domain_error():
    assert issubclass(InvalidUserLanguageError, DomainError)
    assert issubclass(InvalidBusinessNameError, DomainError)
    assert issubclass(InvalidBusinessTypeError, DomainError)
    assert issubclass(InvalidFirstNameError, DomainError)
    assert issubclass(InvalidLastNameError, DomainError)
    assert issubclass(InvalidPhoneNumberError, DomainError)
    assert issubclass(InvalidBusinessCategoryNameError, DomainError)
    assert issubclass(InvalidBusinessCategoryDescriptionError, DomainError)
    assert issubclass(InvalidBusinessCategoryIconError, DomainError)


def test_domain_error_is_exception():
    assert issubclass(InvalidFirstNameError, Exception)
    assert issubclass(InvalidLastNameError, Exception)
    assert issubclass(InvalidUserLanguageError, Exception)
    assert issubclass(InvalidBusinessTypeError, Exception)
    assert issubclass(InvalidBusinessNameError, Exception)
    assert issubclass(InvalidPhoneNumberError, Exception)
    assert issubclass(InvalidBusinessCategoryNameError, Exception)
    assert issubclass(InvalidBusinessCategoryDescriptionError, Exception)
    assert issubclass(InvalidBusinessCategoryIconError, Exception)


def test_exception_can_be_raised_and_caught():
    with pytest.raises(InvalidFirstNameError):
        raise InvalidFirstNameError()


def test_domain_error_preserves_message():
    error = InvalidLastNameError("Invalid last name")

    assert str(error) == "Invalid last name"
    assert error.args == ("Invalid last name",)


def test_invalid_business_category_name_error():
    assert (
        InvalidBusinessCategoryNameError.get_code() == "invalid_business_category_name"
    )


def test_invalid_business_category_name_error_from_instance():
    error = InvalidBusinessCategoryNameError()
    assert error.get_code() == "invalid_business_category_name"


def test_invalid_business_category_description_error():
    assert (
        InvalidBusinessCategoryDescriptionError.get_code()
        == "invalid_business_category_description"
    )


def test_invalid_business_category_description_error_from_instance():
    error = InvalidBusinessCategoryDescriptionError()
    assert error.get_code() == "invalid_business_category_description"


def test_invalid_business_category_icon_error():
    assert (
        InvalidBusinessCategoryIconError.get_code() == "invalid_business_category_icon"
    )


def test_invalid_business_category_icon_error_from_instance():
    error = InvalidBusinessCategoryIconError()
    assert error.get_code() == "invalid_business_category_icon"
