from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmultilvlvalue import DmlChartMultiLvlValue
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalevelproperties import DmlChartDataLevelProperties
    from aspose.words_foss.model.drawing.charts import dmlchartformatcodevalidator
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdummyvalue import DmlChartDummyValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumvalue import DmlChartNumValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue import DmlChartValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype import DmlChartValueType
else:
    dmlchartformatcodevalidator = _lazy_import(globals(), 'dmlchartformatcodevalidator', 'aspose.words_foss.model.drawing.charts', 'dmlchartformatcodevalidator')
    DmlChartDummyValue = _lazy_import(globals(), 'DmlChartDummyValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdummyvalue', 'DmlChartDummyValue')
    DmlChartNumValue = _lazy_import(globals(), 'DmlChartNumValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumvalue', 'DmlChartNumValue')
    DmlChartValueType = _lazy_import(globals(), 'DmlChartValueType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype', 'DmlChartValueType')


class DmlChartMultiLvlNumValue(DmlChartMultiLvlValue):
    def __init__(self, index: int, levelProperties: list[DmlChartDataLevelProperties]) -> None:
        super().__init__(index, DmlChartValueType.MultiLvlNumeric)
        self.__level_properties = levelProperties

    def get_format_code(self, levelIndex: int) -> str:
        if self.__level_properties is not None and len(self.__level_properties) > levelIndex:
            if levelIndex < 0:
                from dotnet.exceptions import ArgumentOutOfRangeException
                raise ArgumentOutOfRangeException()
            return self.__level_properties[levelIndex].format_code
        else:
            return None

    def get_level_value(self, levelIndex: int) -> DmlChartValue:
        levels = self.levels
        if levelIndex < 0 or levelIndex >= self.levels_count or levels[levelIndex] is None:
            return DmlChartDummyValue(self.index, self.value)

        return DmlChartNumValue(self.index, float(levels[levelIndex]), self.get_format_code(levelIndex))

    @property
    def is_date(self) -> bool:
        return dmlchartformatcodevalidator.is_date_format(self.get_format_code(0))

    def set_level_properties(self, levelProperties: list[DmlChartDataLevelProperties]) -> None:
        self.__level_properties = levelProperties

    @property
    def string_value(self) -> str:
        return DmlChartNumValue.value_to_string(self.value, 1.0, self.get_format_code(0))

    @property
    def value(self) -> float:
        levels = self.levels
        if len(levels) == 0:
            from dotnet.exceptions import ArgumentOutOfRangeException
            raise ArgumentOutOfRangeException()
        first = levels[0]
        return float(first) if first is not None else 0.0