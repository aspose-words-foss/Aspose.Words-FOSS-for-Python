from typing import overload

from dotnet.exceptions import InvalidOperationException


def create_value_validation_exception() -> InvalidOperationException:
    return InvalidOperationException(
        "A value for the specified key is missing and the default value is not provided.")


@overload
def validate_default_value(defaultValue: object, /) -> object: ...
@overload
def validate_default_value(defaultValue: int, /) -> int: ...
def validate_default_value(defaultValue: object | int, /) -> object | int:
    # a Python int stands for the C# int overload, which refuses int.MinValue;
    # anything else takes the object overload, which refuses None
    if type(defaultValue) is int:
        if defaultValue != -2147483648:
            return defaultValue
    elif defaultValue is not None:
        return defaultValue
    raise create_value_validation_exception()


@overload
def validate_value(value: object, defaultValue: object, /) -> object: ...
@overload
def validate_value(value: str, defaultValue: str, /) -> str: ...
@overload
def validate_value(value: int, defaultValue: int, /) -> int: ...
def validate_value(value: object | str | int, defaultValue: object | str | int, /) -> object | str | int:
    # two ints stand for the C# int overload; otherwise the object and string
    # overloads, where ValidateDefaultValue(object) only refuses None
    if type(value) is int and type(defaultValue) is int:
        if value != -2147483648:
            return value
        return validate_default_value(defaultValue)
    if value is not None:
        return value
    if defaultValue is not None:
        return defaultValue
    raise create_value_validation_exception()