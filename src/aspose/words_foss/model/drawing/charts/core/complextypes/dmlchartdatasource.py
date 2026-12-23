from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmultilvlstrvalue import DmlChartMultiLvlStrValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartstrvalue import DmlChartStrValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection import DmlChartValueCollection
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalueref import DmlChartValueRef
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype import DmlChartValueType
    from dotnet.encoding import StringBuilder
else:
    DmlChartStrValue = _lazy_import(globals(), 'DmlChartStrValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartstrvalue', 'DmlChartStrValue')
    DmlChartValueCollection = _lazy_import(globals(), 'DmlChartValueCollection', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection', 'DmlChartValueCollection')
    DmlChartValueRef = _lazy_import(globals(), 'DmlChartValueRef', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalueref', 'DmlChartValueRef')
    DmlChartValueType = _lazy_import(globals(), 'DmlChartValueType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype', 'DmlChartValueType')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class DmlChartDataSource:
    def __init__(self) -> None:
        self.__value_ref: DmlChartValueRef = None
        self.__fallback_value_ref: DmlChartValueRef = None
        self.__fallback_value_change_count: int = 0

    def clone(self) -> DmlChartDataSource:
        lhs: DmlChartDataSource = copy.copy(self)

        if self.__value_ref is not None:
            lhs.__value_ref = self.__value_ref.clone()

        if self.is_fallback_value_ref_actual():
            lhs.fallback_value_ref = self.__fallback_value_ref.clone()
        else:
            lhs.__fallback_value_ref = None

        return lhs

    @property
    def fallback_value_ref(self) -> DmlChartValueRef:
        return self.__fallback_value_ref

    @fallback_value_ref.setter
    def fallback_value_ref(self, value: DmlChartValueRef) -> None:
        # A Choice part of an alternate content is always before a fallback part: expect that Values already
        # exists.
        self.__fallback_value_change_count = self.values.value_change_count
        self.__fallback_value_ref = value

    def get_or_generate_fallback_values(self) -> DmlChartValueCollection:
        # Fallback values are needed only for multi-level string values.
        if (self.values is None) or (self.values.value_type != DmlChartValueType.MultiLvlString):
            return None

        # Check for existing fallback values.
        if self.is_fallback_value_ref_actual():
            return self.__fallback_value_ref.values

        fallback_values = DmlChartValueCollection(DmlChartValueType.String)

        for val in self.values:
            value: DmlChartMultiLvlStrValue = val
            sb = StringBuilder()

            for level in value.levels:
                level_value: str = level
                if sb.length > 0:
                    sb.append("\r\n")

                sb.append(level_value)

            fallback_values.add(DmlChartStrValue(value.index, sb.to_string()))

        self.fallback_value_ref = DmlChartValueRef(fallback_values)
        return fallback_values

    def is_fallback_value_ref_actual(self) -> bool:
        return (
            (self.__fallback_value_ref is not None)
            and (self.values is not None)
            and (self.__fallback_value_change_count == self.values.value_change_count)
        )

    @property
    def value_ref(self) -> DmlChartValueRef:
        return self.__value_ref

    @value_ref.setter
    def value_ref(self, value: DmlChartValueRef) -> None:
        self.__value_ref = value
        self.__fallback_value_ref = None

    @property
    def values(self) -> DmlChartValueCollection:
        return self.__value_ref.values if self.__value_ref is not None else None

    @values.setter
    def values(self, value: DmlChartValueCollection) -> None:
        self.value_ref = DmlChartValueRef(value) if value is not None else None