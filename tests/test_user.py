import uuid

import pytest

from sixar.exceptions.domain import (
    InvalidFirstNameError,
    InvalidLastNameError,
    InvalidUserLanguageError,
)
from sixar.user import User


def test_user():
    user1 = User("saeed", "azizi", "+989356141318", "fa")
    assert user1.first_name == "saeed"
    assert user1.last_name == "azizi"
    assert isinstance(user1.id, str)
    assert uuid.UUID(user1.id)
    assert user1.is_active is True
    assert user1.language == "fa"
    assert user1.phone_number == "+989356141318"


def test_deactive():
    user1 = User("saeed", "azizi", "+989356141318", "fa")
    user1.deactivate()
    assert user1.is_active is False


def test_active():
    user1 = User("saeed", "azizi", "+989356141318", "fa")
    user1.deactivate()
    user1.activate()
    assert user1.is_active is True


def test_fa_language():
    user1 = User("saeed", "azizi", "+989356141318", "fa")
    assert user1.language == "fa"


def test_en_language():
    user1 = User("saeed", "azizi", "+989356141318", "en")
    assert user1.language == "en"


def test_strip_first_name():
    user1 = User("   saeed   ", "azizi", "+989356141318", "fa")
    assert user1.first_name == "saeed"


def test_strip_last_name():
    user1 = User("saeed", "   azizi   ", "+989356141318", "fa")
    assert user1.last_name == "azizi"


def test_first_name_whitespace():
    with pytest.raises(InvalidFirstNameError):
        User("     ", "azizi", "+989356141318", "fa")


def test_last_name_whitespace():
    with pytest.raises(InvalidLastNameError):
        User("saeed", "     ", "+989356141318", "fa")


def test_first_name_int():
    with pytest.raises(InvalidFirstNameError):
        User(12345, "azizi", "+989356141318", "fa")


def test_last_name_int():
    with pytest.raises(InvalidLastNameError):
        User("saeed", 234, "+989356141318", "fa")


def test_first_name_nothing():
    with pytest.raises(InvalidFirstNameError):
        User("", "azizi", "+989356141318", "fa")


def test_last_name_nothing():
    with pytest.raises(InvalidLastNameError):
        User("saeed", "", "+989356141318", "fa")


def test_invalid_language():
    with pytest.raises(InvalidUserLanguageError):
        User("saeed", "azizi", "+989356141318", "de")
