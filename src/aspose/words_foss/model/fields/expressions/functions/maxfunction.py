from __future__ import annotations
import math

from aspose.words_foss.model.fields.expressions.functions.aggregatefunction import AggregateFunction
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common.nullabledouble import NullableDouble
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.doubleconstant import DoubleConstant
else:
    NullableDouble = _lazy_import(globals(), 'NullableDouble', 'aspose.foundation.common.nullabledouble', 'NullableDouble')
    DoubleConstant = _lazy_import(globals(), 'DoubleConstant', 'aspose.words_foss.model.fields.expressions.constants.doubleconstant', 'DoubleConstant')


def _math_max(a: float, b: float) -> float:
    # Math.Max of two doubles as .NET 10 gives it: NaN wins, and +0.0 is greater than -0.0.
    if a > b:
        return a
    if a < b:
        return b
    if a == b:
        return b if math.copysign(1.0, a) < 0 else a
    return a if math.isnan(a) else b


class MaxFunction(AggregateFunction):
    def apply(self, currentValue: NullableDouble, parameterValue: float) -> NullableDouble:
        if currentValue.has_value:
            return NullableDouble(_math_max(currentValue.value, parameterValue))

        return NullableDouble(parameterValue)

    def finalize_calculation(self, currentValue: NullableDouble, parameterCount: int) -> NullableDouble:
        if currentValue.has_value:
            return currentValue

        return NullableDouble(0.0)

    @property
    def initial_value(self) -> NullableDouble:
        return NullableDouble.Null

    @property
    def null_cell_reference_substitution(self) -> Constant:
        return DoubleConstant(0.0)