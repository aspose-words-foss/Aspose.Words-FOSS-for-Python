from __future__ import annotations

import math
import numbers
import re
from typing import Any

_INT32_MIN = -(2**31)
_INT32_MAX = 2**31 - 1
_INT_TEXT = re.compile(r"[+-]?[0-9]+")


def _int32(number: int) -> int:
    if not _INT32_MIN <= number <= _INT32_MAX:
        raise OverflowError("Value was either too large or too small for an Int32.")
    return number


class FieldValue:
    """One TIFF tag value as Tiff.get_field returns it; conversions follow System.Convert."""

    __slots__ = ("_value",)

    def __init__(self, value: Any) -> None:
        self._value = value

    @property
    def value(self) -> Any:
        return self._value

    def to_int(self) -> int:
        value = self._value
        if value is None:
            return 0
        if isinstance(value, numbers.Integral):
            return _int32(int(value))
        if isinstance(value, numbers.Real):
            number = float(value)
            if not math.isfinite(number):
                raise OverflowError("Value was either too large or too small for an Int32.")
            return _int32(round(number))
        if isinstance(value, str):
            text = value.strip()
            if _INT_TEXT.fullmatch(text) is None:
                raise ValueError(f"The input string '{value}' was not in a correct format.")
            return _int32(int(text))
        raise TypeError(f"Cannot convert {type(value).__name__} to an Int32.")

    def __repr__(self) -> str:
        return f"FieldValue({self._value!r})"
