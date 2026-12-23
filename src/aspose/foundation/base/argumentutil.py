import math
from typing import overload

from dotnet.globalization import NumberFormatting
from dotnet.exceptions import ArgumentException, ArgumentNullException, ArgumentOutOfRangeException


def both_are_not_null(obj1: object, obj2: object) -> bool:
    return obj1 is not None and obj2 is not None


def both_are_null(obj1: object, obj2: object) -> bool:
    return obj1 is None and obj2 is None


def check_has_chars(value: str, paramName: str) -> None:
    if value is None or value == "":
        raise ArgumentException("The argument cannot be null or empty string.", paramName)


@overload
def check_non_negative(value: int, paramName: str, /) -> None: ...
@overload
def check_non_negative(value: float, paramName: str, /) -> None: ...
def check_non_negative(value: int | float, paramName: str, /) -> None:
    if value < 0 or (isinstance(value, float) and math.isnan(value)):
        raise ArgumentOutOfRangeException(paramName, "Expected a non-negative value.")


def check_not_null(value: object, paramName: str) -> None:
    if value is None:
        raise ArgumentNullException(paramName)


@overload
def check_positive(value: int, paramName: str, /) -> None: ...
@overload
def check_positive(value: float, paramName: str, /) -> None: ...
def check_positive(value: int | float, paramName: str, /) -> None:
    if value <= 0 or (isinstance(value, float) and math.isnan(value)):
        raise ArgumentOutOfRangeException(paramName, "Expected a positive value.")


@overload
def check_range_inclusive(value: int, min: int, max: int, paramName: str, /) -> None: ...
@overload
def check_range_inclusive(value: float, min: float, max: float, paramName: str, /) -> None: ...
def check_range_inclusive(value: int | float, min: int | float, max: int | float, paramName: str, /) -> None:
    if value < min or value > max or (isinstance(value, float) and math.isnan(value)):
        raise ArgumentOutOfRangeException(paramName, "Expected a value between {0} and {1}.".format(_text(min), _text(max)))


def one_is_null(obj1: object, obj2: object) -> bool:
    return (obj1 is None) != (obj2 is None)


def type_and_hash_code_matches(obj1: object, obj2: object) -> bool:
    def hash_code(obj: object) -> int:
        try:
            return hash(obj)
        except TypeError:
            return id(obj)

    return both_are_not_null(obj1, obj2) and type(obj1) is type(obj2) and hash_code(obj1) == hash_code(obj2)


def validate_range(value: float, minMargin: float, minSaturation: float, maxMargin: float, maxSaturation: float, isThrow: bool, paramName: str) -> float:
    if value < minMargin:
        if isThrow:
            raise ArgumentOutOfRangeException(paramName)
        result = minSaturation
    elif value > maxMargin:
        if isThrow:
            raise ArgumentOutOfRangeException(paramName)
        result = maxSaturation
    else:
        result = value
    return float(result)


def _text(value: int | float) -> str:
    return NumberFormatting.double(value, None, None) if isinstance(value, float) else str(value)
