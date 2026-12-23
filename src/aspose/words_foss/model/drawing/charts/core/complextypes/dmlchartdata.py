from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.simpletypes.dimensiontype import DimensionType
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatasource import DmlChartDataSource


class DmlChartData(DmlExtensionListSource):
    def __init__(self) -> None:
        super().__init__()
        self.__data_sources: list[DmlChartDataSource] = []
        self.__id: int = 0

    def clone(self) -> DmlChartData:
        lhs = copy.copy(self)

        lhs.__data_sources = []
        for data_source in self.__data_sources:
            lhs.data_sources.append(data_source.clone())

        lhs.extensions = self.clone_extensions()

        return lhs

    @property
    def data_sources(self) -> list[DmlChartDataSource]:
        return self.__data_sources

    def get_data_source(self, type: DimensionType) -> DmlChartDataSource:
        for data_source in self.__data_sources:
            if data_source.value_ref is not None and data_source.value_ref.dimension_type == type:
                return data_source
        return None

    @property
    def id(self) -> int:
        return self.__id

    @id.setter
    def id(self, value: int) -> None:
        self.__id = value

    def remove_data_source(self, type: DimensionType) -> None:
        for data_source in self.__data_sources:
            if data_source.value_ref is not None and data_source.value_ref.dimension_type == type:
                self.__data_sources.remove(data_source)
                break