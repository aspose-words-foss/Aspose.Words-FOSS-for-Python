from __future__ import annotations
import math

from aspose.words_foss.model.fields.expressions.functions.function import Function
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.constantcollection import ConstantCollection
    from aspose.words_foss.model.fields.expressions.constants.constanttype import ConstantType
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
else:
    ConstantType = _lazy_import(globals(), 'ConstantType', 'aspose.words_foss.model.fields.expressions.constants.constanttype', 'ConstantType')
    DoubleConstant = _lazy_import(globals(), 'DoubleConstant', 'aspose.words_foss.model.fields.expressions.constants.doubleconstant', 'DoubleConstant')


def _floor(value: float) -> float:
    # System.Math.Floor on a double: NaN and the infinities pass through.
    if math.isnan(value) or math.isinf(value):
        return value
    return float(math.floor(value))


def _to_int32(value: float) -> int:
    # (int) of a double: truncates toward zero, saturates, NaN gives 0.
    if math.isnan(value):
        return 0
    if value >= 2147483647.0:
        return 2147483647
    if value <= -2147483648.0:
        return -2147483648
    return int(value)


def _wrap_int32(value: int) -> int:
    # Unchecked C# int arithmetic: keeps the low 32 bits.
    return ((value + 2147483648) & 0xFFFFFFFF) - 2147483648


def _pow10(exponent: int) -> float:
    # Math.Pow(10, exponent) with the int exponent converted to double.
    try:
        return math.pow(10.0, float(exponent))
    except OverflowError:
        return math.inf


def _divide(numerator: float, denominator: float) -> float:
    # C# double division: a zero divisor gives an infinity or NaN.
    if denominator == 0.0:
        if numerator == 0.0 or math.isnan(numerator):
            return math.nan
        sign = math.copysign(1.0, numerator) * math.copysign(1.0, denominator)
        return math.copysign(math.inf, sign)
    return numerator / denominator


def _round_half_even(value: float) -> float:
    # Math.Round(double): ties go to the even neighbour, the sign of zero is kept,
    # NaN and the infinities pass through.
    if math.isnan(value) or math.isinf(value):
        return value
    return math.copysign(float(round(value)), value)


def _round_digits(value: float, digits: int) -> float:
    # Math.Round(double, digits).
    if digits > 15:
        # C# raises ArgumentOutOfRangeException here; this module does not import
        # dotnet.exceptions, so the same message is raised as ValueError.
        raise ValueError(
            "Rounding digits must be between 0 and 15, inclusive. (Parameter 'digits')"
        )
    if not (abs(value) < 1e16):
        return value
    power10 = float(10 ** digits)
    return _round_half_even(value * power10) / power10


class RoundFunction(Function):
    def evaluate_core(self, parameters: ConstantCollection) -> Constant:
        x = parameters[0].value_double
        y = parameters[1].value_double

        number_of_decimal_places = _to_int32(_floor(y))
        if number_of_decimal_places < 0:
            p = _pow10(_wrap_int32(-number_of_decimal_places))
            number_of_decimal_places = 0
            result = _round_half_even(_divide(x, p)) * p
        else:
            result = _round_digits(x, number_of_decimal_places)

        return DoubleConstant.create_from(
            parameters[0], parameters[1], result, number_of_decimal_places
        )

    def is_parameter_type_valid(self, constantType: ConstantType) -> bool:
        return constantType == ConstantType.Double

    @property
    def parameter_count_max(self) -> int:
        return 2

    @property
    def parameter_count_min(self) -> int:
        return 2