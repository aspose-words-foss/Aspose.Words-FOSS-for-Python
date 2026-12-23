from __future__ import annotations

import math


def _double_text(value: float) -> str:
    if math.isnan(value):
        return "NaN"
    if math.isinf(value):
        return "Infinity" if value > 0 else "-Infinity"
    sign = "-" if math.copysign(1.0, value) < 0 else ""
    if value == 0:
        return sign + "0"
    text = repr(abs(value))
    if "e" in text:
        mantissa, exp_text = text.split("e")
        exponent = int(exp_text)
    else:
        mantissa, exponent = text, 0
    if "." in mantissa:
        int_part, frac_part = mantissa.split(".")
    else:
        int_part, frac_part = mantissa, ""
    digits_all = int_part + frac_part
    point = len(int_part) + exponent
    stripped = digits_all.lstrip("0")
    leading = len(digits_all) - len(stripped)
    digits = stripped.rstrip("0")
    decimal_exponent = point - leading - 1
    if decimal_exponent >= 15 or decimal_exponent < -4:
        mant = digits[0]
        if len(digits) > 1:
            mant += "." + digits[1:]
        exp_sign = "+" if decimal_exponent >= 0 else "-"
        return sign + mant + "E" + exp_sign + format(abs(decimal_exponent), "02d")
    if decimal_exponent >= 0:
        int_digits = digits[:decimal_exponent + 1].ljust(decimal_exponent + 1, "0")
        frac_digits = digits[decimal_exponent + 1:]
        body = int_digits + ("." + frac_digits if frac_digits else "")
    else:
        body = "0." + "0" * (-decimal_exponent - 1) + digits
    return sign + body


def _math_max_double(a: float, b: float) -> float:
    if math.isnan(a) or math.isnan(b):
        return math.nan
    if a == b:
        return a if math.copysign(1.0, a) > 0 else b
    return a if a > b else b


class LayoutWidth:
    def __init__(self) -> None:
        self.__min: float = 0.0
        self.__max: float = 0.0

    def add(self, value: float) -> None:
        self.__min += value
        self.__max += value

    def clone(self) -> LayoutWidth:
        lhs = LayoutWidth()
        lhs.min = self.__min
        lhs.max = self.__max
        return lhs

    @property
    def max(self) -> float:
        return self.__max

    @max.setter
    def max(self, value: float) -> None:
        self.__max = value

    @property
    def min(self) -> float:
        return self.__min

    @min.setter
    def min(self, value: float) -> None:
        self.__min = value

    def to_string(self) -> str:
        return _double_text(self.__min) + "/" + _double_text(self.__max)

    def __str__(self) -> str:
        return self.to_string()

    def update(self, newWidth: LayoutWidth) -> None:
        self.__min = _math_max_double(self.__min, newWidth.min)
        self.__max = _math_max_double(self.__max, newWidth.max)