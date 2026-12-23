from __future__ import annotations
import math

from aspose.words_foss.model.fields.expressions.functions.aggregatefunction import AggregateFunction
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common.nullabledouble import NullableDouble
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
else:
    NullableDouble = _lazy_import(globals(), 'NullableDouble', 'aspose.foundation.common.nullabledouble', 'NullableDouble')


class AverageFunction(AggregateFunction):
    def apply(self, currentValue: NullableDouble, parameterValue: float) -> NullableDouble:
        return NullableDouble(currentValue.get_value_or_default() + parameterValue)

    def apply_number_of_decimal_places(self, currentNumberOfDecimalPlaces: int, parameter: DoubleConstant) -> int:
        # If field format does not specified, MS Word uses maximum number of decimal places from arguments of AVERAGE function, but at least 2, for result.
        return max(super().apply_number_of_decimal_places(currentNumberOfDecimalPlaces, parameter), 2)

    @property
    def count_null_values(self) -> bool:
        return False

    def finalize_calculation(self, currentValue: NullableDouble, parameterCount: int) -> NullableDouble:
        if not currentValue.has_value:
            return NullableDouble.Null
        dividend = currentValue.get_value_or_default()
        if parameterCount == 0:
            # C# divides doubles: by zero it gives infinity or NaN, where Python raises
            if dividend == 0.0 or math.isnan(dividend):
                quotient = math.nan
            else:
                quotient = math.copysign(math.inf, dividend)
        else:
            quotient = dividend / parameterCount
        return NullableDouble(quotient)

    @property
    def initial_value(self) -> NullableDouble:
        return NullableDouble.Null