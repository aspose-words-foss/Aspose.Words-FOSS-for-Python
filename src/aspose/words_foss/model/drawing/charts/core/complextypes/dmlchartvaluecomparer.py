from __future__ import annotations
import math

from dotnet.collections import IComparer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue import DmlChartValue
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')


def _double_compare_to(a: float, b: float) -> int:
    """.NET Double.CompareTo: NaN is less than every number and equal to NaN."""
    if a < b:
        return -1
    if a > b:
        return 1
    if a == b:
        return 0
    if math.isnan(a):
        return 0 if math.isnan(b) else -1
    return 1


def _int_compare_to(a: int, b: int) -> int:
    return (a > b) - (a < b)


class DmlChartValueComparer(IComparer):
    def compare(self, x: DmlChartValue, y: DmlChartValue) -> int:
        value_order = _double_compare_to(x.value, y.value)
        if not mathutil.is_zero(value_order):
            return value_order
        index_order = _int_compare_to(x.index, y.index)
        if index_order != 0:
            return index_order
        return 0