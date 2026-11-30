import phonenumbers

from sixar.exceptions.domain import InvalidPhoneNumberError


class PhoneValidator:
    def validate(self, phone_number):
        if not isinstance(phone_number, str):
            raise InvalidPhoneNumberError
        if (
            not phone_number.startswith("+98")
            or not phone_number[3:].isascii()
            or not phone_number[3:].isdigit()
        ):
            raise InvalidPhoneNumberError

        try:
            ir_phone = phonenumbers.parse(phone_number, "IR")
            if not phonenumbers.is_valid_number(ir_phone):
                raise InvalidPhoneNumberError
            if (
                phonenumbers.number_type(ir_phone)
                != phonenumbers.PhoneNumberType.MOBILE
            ):
                raise InvalidPhoneNumberError
        except phonenumbers.NumberParseException as exp:
            raise InvalidPhoneNumberError from exp

        return phonenumbers.format_number(ir_phone, phonenumbers.PhoneNumberFormat.E164)
