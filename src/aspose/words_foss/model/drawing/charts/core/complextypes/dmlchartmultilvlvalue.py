from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue import DmlChartValue
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype import DmlChartValueType
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')


class DmlChartMultiLvlValue(DmlChartValue):
    def __init__(self, index: int, valueType: DmlChartValueType) -> None:
        super().__init__(index, valueType)
        self.__multi_level_string: str = None
        self.__levels: list[object] = []

    def add_level_value(self, value: object, levelIndex: int) -> None:
        if levelIndex >= 0:
            while len(self.__levels) <= levelIndex:
                self.__levels.append(None)
            self.__levels[levelIndex] = value
        else:
            self.__levels.append(value)

        text_value = value if isinstance(value, str) else None

        # WORDSNET-23206 To render a multilevel value, MS Word uses the text of all levels, sorted in reverse order.
        if text_value:
            previous = '' if self.__multi_level_string is None else self.__multi_level_string
            self.__multi_level_string = text_value + controlchar.Space + previous

        self.mark_collection_as_changed()

    def clone(self) -> DmlChartValue:
        lhs = super().clone()

        lhs.__levels = []
        for value in self.__levels:
            lhs.__levels.append(value)

        return lhs

    @property
    def levels(self) -> list[object]:
        return self.__levels

    @property
    def levels_count(self) -> int:
        return len(self.levels)

    @property
    def string_value(self) -> str:
        return self.__multi_level_string