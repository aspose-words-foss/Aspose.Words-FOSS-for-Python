from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.simpletypes.dimensiontype import DimensionType
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatasource import DmlChartDataSource
    from aspose.words_foss.model.drawing.charts.core.dmlchartrenderingdata import DmlChartRenderingData
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue import DmlChartValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection import DmlChartValueCollection
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype import DmlChartValueType
else:
    DmlChartDataSource = _lazy_import(globals(), 'DmlChartDataSource', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatasource', 'DmlChartDataSource')
    DmlChartRenderingData = _lazy_import(globals(), 'DmlChartRenderingData', 'aspose.words_foss.model.drawing.charts.core.dmlchartrenderingdata', 'DmlChartRenderingData')
    DmlChartValueCollection = _lazy_import(globals(), 'DmlChartValueCollection', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection', 'DmlChartValueCollection')
    DmlChartValueType = _lazy_import(globals(), 'DmlChartValueType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype', 'DmlChartValueType')


class DmlChartDimensionData:
    def __init__(self, dataSource: DmlChartDataSource) -> None:
        self.__data_source = dataSource
        self.__data = None

    def clone(self) -> DmlChartDimensionData:
        lhs = copy.copy(self)
        lhs.__data_source = self.__data_source.clone()
        if self.__data is not None:
            lhs.__data = self.__data.clone(lhs.values)
        return lhs

    def copy_data_from(self, source: DmlChartDimensionData) -> None:
        if source.is_empty:
            return
        self.__data = source.data.clone()

    @property
    def data(self) -> DmlChartRenderingData:
        if self.__data is None:
            if self.values is None:
                return None
            self.__data = DmlChartRenderingData(self.values)
        return self.__data

    @property
    def data_source(self) -> DmlChartDataSource:
        return self.__data_source

    @property
    def dimension_type(self) -> DimensionType:
        return self.__data_source.value_ref.dimension_type

    @dimension_type.setter
    def dimension_type(self, value: DimensionType) -> None:
        self.__data_source.value_ref.dimension_type = value

    @staticmethod
    def get_dummy_collection(valueCount: int, valuesType: DmlChartValueType) -> DmlChartValueCollection:
        dummy_collection = DmlChartValueCollection(valuesType)
        dummy_collection.value_count = valueCount
        dummy_collection.fill_with_dummy_values()
        return dummy_collection

    @staticmethod
    def get_dummy_dimension_data(valueCount: int) -> DmlChartDimensionData:
        dummy_source = DmlChartDataSource()
        dummy_source.values = DmlChartDimensionData.get_dummy_collection(valueCount, DmlChartValueType.Numeric)
        return DmlChartDimensionData(dummy_source)

    def get_value(self, index: int) -> DmlChartValue:
        data = self.data
        if data is not None:
            return data.get_value(index)
        return DmlChartRenderingData.get_value(None, index)

    @property
    def is_date(self) -> bool:
        data = self.data
        return data is not None and data.is_date

    @property
    def is_empty(self) -> bool:
        return self.values is None

    @property
    def value_type(self) -> DmlChartValueType:
        data = self.data
        return data.value_type if data is not None else DmlChartValueType.None_

    @property
    def values(self) -> DmlChartValueCollection:
        return self.__data_source.values if self.__data_source is not None else None

    @values.setter
    def values(self, value: DmlChartValueCollection) -> None:
        self.__data_source.values = value
        self.__data = None