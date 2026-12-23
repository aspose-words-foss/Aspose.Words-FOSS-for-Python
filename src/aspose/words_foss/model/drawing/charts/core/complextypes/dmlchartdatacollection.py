from __future__ import annotations

import copy
from typing import Iterator, overload

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import dictionaryextension
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdata import DmlChartData
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    DmlChartData = _lazy_import(globals(), 'DmlChartData', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdata', 'DmlChartData')


class DmlChartDataCollection(DmlExtensionListSource):
    def __init__(self) -> None:
        super().__init__()
        self.__data: dict[int, DmlChartData] = {}
        self.__last_data_id: int = -1

    @overload
    def add(self, data: DmlChartData, /) -> None: ...
    @overload
    def add(self) -> DmlChartData: ...
    def add(self, data: DmlChartData = ..., /) -> None | DmlChartData:
        if data is ...:
            data = DmlChartData()
            data.id = self.get_next_data_id()
            self.add(data)
            return data
        self.__data[data.id] = data
        return None

    def clear(self) -> None:
        self.__data.clear()

    def clone(self) -> DmlChartDataCollection:
        lhs: DmlChartDataCollection = copy.copy(self)
        lhs.__data = {}
        for item in self.__data.values():
            lhs.add(item.clone())
        lhs.extensions = self.clone_extensions()
        return lhs

    @property
    def count(self) -> int:
        return len(self.__data)

    def get_enumerator(self) -> Iterator[DmlChartData]:
        return iter(self.__data.values())

    def __iter__(self) -> Iterator[DmlChartData]:
        return iter(self.get_enumerator())

    def get_next_data_id(self) -> int:
        next_id = self.__last_data_id
        while True:
            next_id += 1
            if next_id not in self.__data:
                break
        self.__last_data_id = next_id
        return next_id

    def remove(self, id: int) -> None:
        self.__data.pop(id, None)

    def __getitem__(self, dataId: int) -> DmlChartData:
        return dictionaryextension.get_value_or_null(self.__data, dataId)