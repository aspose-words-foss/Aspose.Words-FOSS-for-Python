from __future__ import annotations
from aspose.words_foss.model.fields.expressions.functions.aggregatefunction import AggregateFunction
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common.nullabledouble import NullableDouble
else:
    NullableDouble = _lazy_import(globals(), 'NullableDouble', 'aspose.foundation.common.nullabledouble', 'NullableDouble')


class SumFunction(AggregateFunction):
    def apply(self, currentValue: NullableDouble, parameterValue: float) -> NullableDouble:
        return NullableDouble(currentValue.get_value_or_default() + parameterValue)