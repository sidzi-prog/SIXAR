import uuid

import pytest

from sixar.business_category import BusinessCategory
from sixar.exceptions.domain import (
    InvalidBusinessCategoryDescriptionError,
    InvalidBusinessCategoryIconError,
    InvalidBusinessCategoryNameError,
)


def test_business_category():
    category = BusinessCategory(
        name_fa="زیبایی و مراقبت شخصی",
        name_en="Beauty & Personal Care",
        description_fa="هرچیزی در مورد زیبایی رو میتونی پیدا کنی",
        description_en="you can find everything about beauty",
    )
    assert category.name_fa == "زیبایی و مراقبت شخصی"
    assert category.description_en == "you can find everything about beauty"
    assert category.description_fa == "هرچیزی در مورد زیبایی رو میتونی پیدا کنی"
    assert isinstance(category.id, str)
    assert uuid.UUID(category.id)
    assert category.is_active is True
    assert category.icon is None


def test_rejects_blank_name_fa():
    with pytest.raises(InvalidBusinessCategoryNameError):
        BusinessCategory(
            name_fa="",
            name_en="Beauty & Personal Care",
            description_fa="هرچیزی در مورد زیبایی رو میتونی پیدا کنی",
            description_en="you can find everything about beauty",
        )


def test_rejects_non_string_name_fa():
    with pytest.raises(InvalidBusinessCategoryNameError):
        BusinessCategory(
            name_fa=123,
            name_en="Beauty & Personal Care",
            description_fa="هرچیزی در مورد زیبایی رو میتونی پیدا کنی",
            description_en="you can find everything about beauty",
        )


def test_rejects_blank_name_en():
    with pytest.raises(InvalidBusinessCategoryNameError):
        BusinessCategory(
            name_fa="زیبایی و مراقبت شخصی",
            name_en="",
            description_fa="هرچیزی در مورد زیبایی رو میتونی پیدا کنی",
            description_en="you can find everything about beauty",
        )


def test_rejects_non_string_name_en():
    with pytest.raises(InvalidBusinessCategoryNameError):
        BusinessCategory(
            name_fa="زیبایی و مراقبت شخصی",
            name_en=123,
            description_fa="هرچیزی در مورد زیبایی رو میتونی پیدا کنی",
            description_en="you can find everything about beauty",
        )


def test_whitespace_only_name_fa():
    with pytest.raises(InvalidBusinessCategoryNameError):
        BusinessCategory(
            name_fa="    ",
            name_en="Beauty & Personal Care",
            description_fa="هرچیزی در مورد زیبایی رو میتونی پیدا کنی",
            description_en="you can find everything about beauty",
        )


def test_whitespace_only_name_en():
    with pytest.raises(InvalidBusinessCategoryNameError):
        BusinessCategory(
            name_fa="زیبایی و مراقبت شخصی",
            name_en="   ",
            description_fa="هرچیزی در مورد زیبایی رو میتونی پیدا کنی",
            description_en="you can find everything about beauty",
        )


def test_strip_name_fa():
    category = BusinessCategory(
        name_fa="  زیبایی و مراقبت شخصی  ",
        name_en="Beauty & Personal Care",
        description_fa="هرچیزی در مورد زیبایی رو میتونی پیدا کنی",
        description_en="you can find everything about beauty",
    )
    assert category.name_fa == "زیبایی و مراقبت شخصی"


def test_strip_name_en():
    category = BusinessCategory(
        name_fa="زیبایی و مراقبت شخصی",
        name_en="  Beauty & Personal Care  ",
        description_fa="هرچیزی در مورد زیبایی رو میتونی پیدا کنی",
        description_en="you can find everything about beauty",
    )
    assert category.name_en == "Beauty & Personal Care"


def test_non_string_description_fa():
    with pytest.raises(InvalidBusinessCategoryDescriptionError):
        BusinessCategory(
            name_fa="زیبایی و مراقبت شخصی",
            name_en="Beauty & Personal Care",
            description_fa=123,
            description_en="you can find everything about beauty",
        )


def test_non_string_description_en():
    with pytest.raises(InvalidBusinessCategoryDescriptionError):
        BusinessCategory(
            name_fa="زیبایی و مراقبت شخصی",
            name_en="Beauty & Personal Care",
            description_fa="هرچیزی در مورد زیبایی رو میتونی پیدا کنی",
            description_en=123,
        )


def test_descriptions_none():
    category = BusinessCategory(
        name_fa="زیبایی و مراقبت شخصی",
        name_en="Beauty & Personal Care",
        description_fa=None,
        description_en=None,
    )
    assert category.description_fa is None
    assert category.description_en is None


def test_descriptions_blank():
    category = BusinessCategory(
        name_fa="زیبایی و مراقبت شخصی",
        name_en="Beauty & Personal Care",
        description_fa="",
        description_en="",
    )
    assert category.description_fa is None
    assert category.description_en is None


def test_descriptions_whitespace_only():
    category = BusinessCategory(
        name_fa="زیبایی و مراقبت شخصی",
        name_en="Beauty & Personal Care",
        description_fa="  ",
        description_en="   ",
    )
    assert category.description_fa is None
    assert category.description_en is None


def test_strip_description_fa():
    category = BusinessCategory(
        name_fa="زیبایی و مراقبت شخصی",
        name_en="Beauty & Personal Care",
        description_fa="   هرچیزی در مورد زیبایی رو میتونی پیدا کنی   ",
        description_en="you can find everything about beauty",
    )
    assert category.description_fa == "هرچیزی در مورد زیبایی رو میتونی پیدا کنی"


def test_strip_description_en():
    category = BusinessCategory(
        name_fa="زیبایی و مراقبت شخصی",
        name_en="Beauty & Personal Care",
        description_fa="هرچیزی در مورد زیبایی رو میتونی پیدا کنی",
        description_en="  you can find everything about beauty  ",
    )
    assert category.description_en == "you can find everything about beauty"


def test_non_string_icon():
    with pytest.raises(InvalidBusinessCategoryIconError):
        BusinessCategory(
            name_fa="زیبایی و مراقبت شخصی",
            name_en="Beauty & Personal Care",
            description_fa="هرچیزی در مورد زیبایی رو میتونی پیدا کنی",
            description_en="you can find everything about beauty",
            icon=123,
        )


def test_icon_blank():
    category = BusinessCategory(
        name_fa="زیبایی و مراقبت شخصی",
        name_en="Beauty & Personal Care",
        description_fa="هرچیزی در مورد زیبایی رو میتونی پیدا کنی",
        description_en="you can find everything about beauty",
        icon="",
    )
    assert category.icon is None


def test_icon_whitespace_only():
    category = BusinessCategory(
        name_fa="زیبایی و مراقبت شخصی",
        name_en="Beauty & Personal Care",
        description_fa="هرچیزی در مورد زیبایی رو میتونی پیدا کنی",
        description_en="you can find everything about beauty",
        icon="   ",
    )
    assert category.icon is None


def test_strip_icon():
    category = BusinessCategory(
        name_fa="زیبایی و مراقبت شخصی",
        name_en="Beauty & Personal Care",
        description_fa="هرچیزی در مورد زیبایی رو میتونی پیدا کنی",
        description_en="you can find everything about beauty",
        icon="  beauty-icon  ",
    )
    assert category.icon == "beauty-icon"


def test_deactivate():
    category = BusinessCategory(
        name_fa="زیبایی و مراقبت شخصی",
        name_en="Beauty & Personal Care",
        description_fa="هرچیزی در مورد زیبایی رو میتونی پیدا کنی",
        description_en="you can find everything about beauty",
        icon="beauty-icon",
    )
    category.deactivate()
    assert category.is_active is False


def test_activate():
    category = BusinessCategory(
        name_fa="زیبایی و مراقبت شخصی",
        name_en="Beauty & Personal Care",
        description_fa="هرچیزی در مورد زیبایی رو میتونی پیدا کنی",
        description_en="you can find everything about beauty",
        icon="beauty-icon",
    )
    category.deactivate()
    category.activate()
    assert category.is_active is True
