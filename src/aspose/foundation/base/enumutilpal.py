from enum import Enum, Flag
from typing import overload

from dotnet.exceptions import ArgumentException


def enum_or_int_equals(objA: object, objB: object) -> bool:
    if ((isinstance(objA, Enum) or type(objA) is int)
            and (isinstance(objB, Enum) or type(objB) is int)):
        return int(objA) == int(objB)
    # C# throws NullReferenceException here when objA is null; == does not.
    # Boxed values compare only with their own type, as C# Equals does.
    return type(objA) is type(objB) and bool(objA == objB)


@overload
def get_effective_array_length(enumType: type, defaultValue: int, /) -> int: ...
@overload
def get_effective_array_length(enumType: type, /) -> int: ...
def get_effective_array_length(enumType: type, defaultValue: int = ..., /) -> int:
    # Ensure that the specified type is a non-flag enum type.
    if not issubclass(enumType, Enum):
        raise ArgumentException("Type provided must be an Enum.")

    min_value = 2147483647
    max_value = -2147483648
    count = 0
    for member in list(enumType):
        value = int(member)
        if value > max_value:
            max_value = value
        if value < min_value:
            min_value = value
        count += 1

    # Ensure that the enum has at least one value and its min value is greater or equal to zero.

    # Ensure that the enum does not have too large "holes" between its sequential values.
    # Let's use 50% as a threshold for these holes' sum length.
    # int arithmetic wraps in C#: maxValue + 1 is int.MinValue when maxValue is int.MaxValue.
    calculated = ((max_value + 1 + 2147483648) & 4294967295) - 2147483648
    # The division is a double division in C#: a zero divisor gives +Infinity for a positive
    # count (NaN for zero) and raises nothing.

    if defaultValue is ...:
        return calculated

    if defaultValue != calculated:
        raise ArgumentException(
            "Please update defaultValue of effective array length: it should be greater then max value of the enum."
            + "\r\nEnum Type: " + f"{enumType.__module__}.{enumType.__qualname__}"
            + "\r\ndefaultValue: " + str(defaultValue)
            + "\r\ncalculated EffectiveArrayLength: " + str(calculated))
    return defaultValue