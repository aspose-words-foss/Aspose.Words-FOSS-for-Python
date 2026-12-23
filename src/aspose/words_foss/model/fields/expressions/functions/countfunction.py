from __future__ import annotations
from aspose.words_foss.model.fields.expressions.functions.aggregatefunction import AggregateFunction
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common.nullabledouble import NullableDouble
else:
    NullableDouble = _lazy_import(globals(), 'NullableDouble', 'aspose.foundation.common.nullabledouble', 'NullableDouble')


class CountFunction(AggregateFunction):
    @property
    def count_null_values(self) -> bool:
        return False

    def finalize_calculation(self, currentValue: NullableDouble, parameterCount: int) -> NullableDouble:
        return NullableDouble(parameterCount)