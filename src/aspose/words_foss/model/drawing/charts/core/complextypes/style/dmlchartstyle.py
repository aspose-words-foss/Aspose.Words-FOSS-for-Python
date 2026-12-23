from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyleitem import DmlChartStyleItem
from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartmarkerlayout import DmlChartMarkerLayout
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyleentry import DmlChartStyleEntry
else:
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DmlChartStyleEntry = _lazy_import(globals(), 'DmlChartStyleEntry', 'aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyleentry', 'DmlChartStyleEntry')


class DmlChartStyle(DmlExtensionListSource):
    def __init__(self) -> None:
        super().__init__()
        self.__style_entries: IntToObjDictionary[DmlChartStyleEntry] = IntToObjDictionary()
        self.__data_point_marker_layout: DmlChartMarkerLayout = None
        self.__id: str = None

    @staticmethod
    def all_style_items() -> list[DmlChartStyleItem]:
        return list(DmlChartStyleItem)

    def clone(self) -> DmlChartStyle:
        lhs = copy.copy(self)
        lhs.__style_entries = IntToObjDictionary()
        for index in DmlChartStyle.all_style_items():
            if self.__style_entries[int(index)] is not None:
                lhs[index] = self[index].clone()
        if self.__data_point_marker_layout is not None:
            lhs.__data_point_marker_layout = self.__data_point_marker_layout.clone()
        lhs.extensions = self.clone_extensions()
        return lhs

    @property
    def data_point_marker_layout(self) -> DmlChartMarkerLayout:
        return self.__data_point_marker_layout

    @data_point_marker_layout.setter
    def data_point_marker_layout(self, value: DmlChartMarkerLayout) -> None:
        self.__data_point_marker_layout = value

    @property
    def id(self) -> str:
        return self.__id

    @id.setter
    def id(self, value: str) -> None:
        self.__id = value

    @property
    def int_id(self) -> int:
        return formatterpal.try_parse_int(self.__id)

    @staticmethod
    def is_required_style_item(item: DmlChartStyleItem) -> bool:
        return item != DmlChartStyleItem.DataLabelCallout

    def __getitem__(self, index: DmlChartStyleItem) -> DmlChartStyleEntry:
        result = self.__style_entries[int(index)]
        if result is None and DmlChartStyle.is_required_style_item(index):
            result = DmlChartStyleEntry()
            self.__style_entries[int(index)] = result
        return result

    def __setitem__(self, index: DmlChartStyleItem, value: DmlChartStyleEntry) -> None:
        self.__style_entries[int(index)] = value