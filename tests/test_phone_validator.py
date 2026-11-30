import pytest

from sixar.exceptions.domain import InvalidPhoneNumberError
from sixar.validators.phone import PhoneValidator


def test_validate_ir_phone():
    phone = PhoneValidator()
    phone_number = phone.validate("+989123456789")
    assert phone_number == "+989123456789"


def test_wrong_country_code():
    phone = PhoneValidator()
    with pytest.raises(InvalidPhoneNumberError):
        phone.validate("+19123456789")


def test_missing_plus_sign():
    phone = PhoneValidator()
    with pytest.raises(InvalidPhoneNumberError):
        phone.validate("989123456789")


def test_reject_persian_digits():
    phone = PhoneValidator()
    with pytest.raises(InvalidPhoneNumberError):
        phone.validate("+989123۱۴۱۳۱۸")


def test_reject_arabic_digits():
    phone = PhoneValidator()
    with pytest.raises(InvalidPhoneNumberError):
        phone.validate("+989123١٤١٣١٨")


def test_reject_whitespaces():
    phone = PhoneValidator()
    with pytest.raises(InvalidPhoneNumberError):
        phone.validate("+98 9123456789")


def test_reject_underscore():
    phone = PhoneValidator()
    with pytest.raises(InvalidPhoneNumberError):
        phone.validate("+98_9123456789")


def test_reject_hyphen():
    phone = PhoneValidator()
    with pytest.raises(InvalidPhoneNumberError):
        phone.validate("+98-9123456789")


def test_reject_invalid_length():
    phone = PhoneValidator()
    with pytest.raises(InvalidPhoneNumberError):
        phone.validate("+98912365")


def test_reject_integer_input():
    phone = PhoneValidator()
    with pytest.raises(InvalidPhoneNumberError):
        phone.validate(+989123456789)


def test_reject_none_input():
    phone = PhoneValidator()
    with pytest.raises(InvalidPhoneNumberError):
        phone.validate(None)


def test_reject_empty_string():
    phone = PhoneValidator()
    with pytest.raises(InvalidPhoneNumberError):
        phone.validate("")


def test_reject_not_mobile():
    phone = PhoneValidator()
    with pytest.raises(InvalidPhoneNumberError):
        phone.validate("+986134451252")
