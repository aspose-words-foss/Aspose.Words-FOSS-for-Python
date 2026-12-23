from __future__ import annotations

import copy
import math
import struct
from typing import TYPE_CHECKING

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatasource import DmlChartDataSource
    from aspose.words_foss.model.drawing.charts.core.dmlchartdimensiondata import DmlChartDimensionData
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumvalue import DmlChartNumValue
    from aspose.words_foss.model.drawing.charts.core.dmlchartrenderingutil import get_stacked_maximums
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue import DmlChartValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection import DmlChartValueCollection
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype import DmlChartValueType
    from aspose.words_foss.model.drawing.charts.core.simpletypes.errorbardirection import ErrorBarDirection
    from aspose.words_foss.model.drawing.charts.core.simpletypes.errorbartype import ErrorBarType
    from aspose.words_foss.model.drawing.charts.core.simpletypes.errorvaluetype import ErrorValueType
    from aspose.words_foss.model.drawing.charts.core.simpletypes.grouping import Grouping
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DmlChartDataSource = _lazy_import(globals(), 'DmlChartDataSource', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatasource', 'DmlChartDataSource')
    DmlChartDimensionData = _lazy_import(globals(), 'DmlChartDimensionData', 'aspose.words_foss.model.drawing.charts.core.dmlchartdimensiondata', 'DmlChartDimensionData')
    DmlChartNumValue = _lazy_import(globals(), 'DmlChartNumValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumvalue', 'DmlChartNumValue')
    get_stacked_maximums = _lazy_import(globals(), 'get_stacked_maximums', 'aspose.words_foss.model.drawing.charts.core.dmlchartrenderingutil', 'get_stacked_maximums')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    DmlChartValue = _lazy_import(globals(), 'DmlChartValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue', 'DmlChartValue')
    DmlChartValueCollection = _lazy_import(globals(), 'DmlChartValueCollection', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection', 'DmlChartValueCollection')
    DmlChartValueType = _lazy_import(globals(), 'DmlChartValueType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype', 'DmlChartValueType')
    ErrorBarDirection = _lazy_import(globals(), 'ErrorBarDirection', 'aspose.words_foss.model.drawing.charts.core.simpletypes.errorbardirection', 'ErrorBarDirection')
    ErrorBarType = _lazy_import(globals(), 'ErrorBarType', 'aspose.words_foss.model.drawing.charts.core.simpletypes.errorbartype', 'ErrorBarType')
    ErrorValueType = _lazy_import(globals(), 'ErrorValueType', 'aspose.words_foss.model.drawing.charts.core.simpletypes.errorvaluetype', 'ErrorValueType')
    Grouping = _lazy_import(globals(), 'Grouping', 'aspose.words_foss.model.drawing.charts.core.simpletypes.grouping', 'Grouping')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartseries import ChartSeries


class DmlChartErrorBars(DmlExtensionListSource):
    def __init__(self) -> None:
        super().__init__()
        self.__err_bar_type: ErrorBarType = ErrorBarType(0)
        self.__err_dir: ErrorBarDirection = ErrorBarDirection.Y
        self.__err_val_type: ErrorValueType = ErrorValueType(0)
        self.__minus: DmlChartDimensionData = None
        self.__plus: DmlChartDimensionData = None
        self.__no_end_cap: bool = False
        self.__sp_pr: DmlChartSpPr = None
        self.__val: float = 0.0
        self.__series: ChartSeries = None
        self.__minus_values: DmlChartDimensionData = None
        self.__plus_values: DmlChartDimensionData = None
        self.__average_value: DmlChartValue = None

    @property
    def average_value(self) -> DmlChartValue:
        if self.__average_value is None:
            self.__average_value = self.calculate_average_value(
                self.__series.x if self.err_dir == ErrorBarDirection.X else self.__series.y)
        return self.__average_value

    def calculate_average_value(self, sourceCollection: DmlChartDimensionData) -> DmlChartValue:
        total = 0.0
        not_null_and_not_nan_values_count = 0
        for i in range(sourceCollection.data.value_count):
            value = sourceCollection.get_value(i)
            x = self.__series.x.get_value(i)
            y = self.__series.y.get_value(i)

            # Calculate number of valid values.
            if not DmlChartValue.is_null_or_na_n(x) and not DmlChartValue.is_null_or_na_n(y):
                not_null_and_not_nan_values_count += 1

            if not DmlChartValue.is_null_or_na_n(value):
                total += value.value

        return DmlChartNumValue(
            0,
            0.0 if not_null_and_not_nan_values_count == 0
            else total / not_null_and_not_nan_values_count,
            sourceCollection.data.format_code)

    def calculate_error_values(self) -> None:
        # Depending on the error bar direction, use collection of X or Y values as a source collection
        # for calculating absolute error values in units of the corresponding series values.
        source_collection = self.get_chart_dimension_data()

        # Stacked maximums are used to calculate errors for percent staked charts.
        stacked_maximums = get_stacked_maximums(self.__series.chart)

        self.__plus_values = self.create_error_chart_dimension_data(source_collection)
        self.__minus_values = self.create_error_chart_dimension_data(source_collection)

        error = self.get_fixed_error(source_collection)

        # Calculate values of plus and minus errors.
        # WORDSNET-22213 Error bars should be rendered only for non-empty points.
        for i in range(self.__series.last_non_empty_value_index + 1):
            source_value = source_collection.get_value(i)

            # No error bar should be applied to null value, so simply do nothing.
            if source_value is None:
                continue

            plus_absolute_value = source_value.value
            minus_absolute_value = source_value.value

            err_val_type = self.err_val_type
            if err_val_type == ErrorValueType.Percentage:
                # It seems, MS Word always uses original value (not staked) for calculating percent error.
                # So do the same.
                error = self.calculate_percentage_error(
                    source_collection.data.get_original_value(i),
                    struct.unpack("f", struct.pack("f", self.val))[0])
                stacked_error = self.get_stacked_error_value(error, stacked_maximums[i])
                plus_absolute_value += stacked_error
                minus_absolute_value -= stacked_error
            elif err_val_type == ErrorValueType.CustomErrorBars:
                plus_error = self.plus.get_value(source_value.index)
                minus_error = self.minus.get_value(source_value.index)

                plus_error_value = 0.0 if plus_error is None else plus_error.value
                minus_error_value = 0.0 if minus_error is None else minus_error.value
                plus_absolute_value += self.get_stacked_error_value(plus_error_value, stacked_maximums[i])
                minus_absolute_value -= self.get_stacked_error_value(minus_error_value, stacked_maximums[i])
            elif err_val_type == ErrorValueType.StandardDeviation:
                plus_absolute_value = self.average_value.value + error
                minus_absolute_value = self.average_value.value - error
            elif err_val_type == ErrorValueType.FixedValue:
                stacked_error = self.get_stacked_error_value(error, stacked_maximums[i])
                plus_absolute_value += stacked_error
                minus_absolute_value -= stacked_error
            else:
                # StandardError and the default case.
                plus_absolute_value += error
                minus_absolute_value -= error

            self.__plus_values.data.add_value(DmlChartNumValue(source_value.index, plus_absolute_value))
            self.__minus_values.data.add_value(DmlChartNumValue(source_value.index, minus_absolute_value))

    @staticmethod
    def calculate_percentage_error(value: DmlChartValue, errValue: float) -> float:
        return 0.0 if DmlChartValue.is_null_or_na_n(value) else value.value * errValue / 100

    @staticmethod
    def calculate_standard_deviation(sourceCollection: DmlChartDimensionData, avgValue: DmlChartValue,
                                     value: float) -> float:
        # Calculate sum of the population standard deviation,
        # first compute the difference of each data point from the mean (avgPoint),
        # and square the result of each, then sum.
        n = sourceCollection.data.value_count
        population = 0.0
        for i in range(n):
            current_value = sourceCollection.get_value(i)
            if not DmlChartValue.is_null_or_na_n(current_value):
                population += struct.unpack(
                    "f", struct.pack("f", (current_value.value - avgValue.value) ** 2))[0]

        # Calculate a standard deviation as a sqrt of avg value of population.
        # With no values the quotient is NaN, as IEEE division gives it.
        deviation = math.sqrt(population / n if n != 0 else math.nan)
        deviation *= 1.0 if mathutil.is_zero(value) else value
        return deviation

    @staticmethod
    def calculate_standard_error(sourceCollection: DmlChartDimensionData, avgValue: DmlChartValue,
                                 value: float) -> float:
        n = sourceCollection.data.value_count
        deviation = DmlChartErrorBars.calculate_standard_deviation(sourceCollection, avgValue, value)
        return deviation / math.sqrt(n) if n != 0 else math.nan

    def clone(self) -> DmlChartErrorBars:
        lhs = copy.copy(self)
        if self.__sp_pr is not None:
            lhs.__sp_pr = self.__sp_pr.clone()

        if self.__plus_values is not None:
            lhs.__plus_values = self.__plus_values.clone()

        if self.__minus_values is not None:
            lhs.__minus_values = self.__minus_values.clone()

        if self.__average_value is not None:
            lhs.__average_value = self.__average_value.clone()

        lhs.extensions = self.clone_extensions()

        if self.__minus is not None:
            lhs.__minus = self.__minus.clone()

        if self.__plus is not None:
            lhs.__plus = self.__plus.clone()

        return lhs

    @staticmethod
    def create_error_chart_dimension_data(source: DmlChartDimensionData) -> DmlChartDimensionData:
        error_source = DmlChartDataSource()
        error_source.values = DmlChartValueCollection(DmlChartValueType.Numeric)
        error_source.values.value_count = source.data.value_count
        error_source.values.format_code = source.data.format_code

        return DmlChartDimensionData(error_source)

    @property
    def err_bar_type(self) -> ErrorBarType:
        return self.__err_bar_type

    @err_bar_type.setter
    def err_bar_type(self, value: ErrorBarType) -> None:
        self.__err_bar_type = value

    @property
    def err_dir(self) -> ErrorBarDirection:
        return self.__err_dir

    @err_dir.setter
    def err_dir(self, value: ErrorBarDirection) -> None:
        self.__err_dir = value

    @property
    def err_val_type(self) -> ErrorValueType:
        return self.__err_val_type

    @err_val_type.setter
    def err_val_type(self, value: ErrorValueType) -> None:
        self.__err_val_type = value

    def get_chart_dimension_data(self) -> DmlChartDimensionData:
        if self.err_dir == ErrorBarDirection.X:
            return self.get_x_values_source()
        return self.__series.y

    def get_fixed_error(self, sourceCollection: DmlChartDimensionData) -> float:
        error = 0.0
        err_val_type = self.err_val_type
        if err_val_type == ErrorValueType.StandardDeviation:
            error = DmlChartErrorBars.calculate_standard_deviation(
                sourceCollection, self.average_value, self.val)
        elif err_val_type == ErrorValueType.StandardError:
            error = DmlChartErrorBars.calculate_standard_error(
                sourceCollection, self.average_value, self.val)
        elif err_val_type == ErrorValueType.FixedValue:
            error = struct.unpack("f", struct.pack("f", self.val))[0]
        # Percentage and custom errors are specific for each concrete point, so they will be calculated later.
        return error

    def get_stacked_error_value(self, error: float, stackedMaximum: float) -> float:
        if not self.is_percent_stacked:
            return error
        if stackedMaximum != 0:
            return error / stackedMaximum
        # Division by zero as IEEE 754 gives it, without an exception, as C# does.
        if error == 0 or math.isnan(error):
            return math.nan
        return math.copysign(math.inf, error) * math.copysign(1.0, stackedMaximum)

    def get_x_values_source(self) -> DmlChartDimensionData:
        # WORDSNET-21470 If XValues is empty, MS Words uses the source with "dummy" values.
        if self.__series.x.is_empty:
            return DmlChartDimensionData.get_dummy_dimension_data(
                self.__series.last_non_empty_value_index + 1)
        return self.__series.x

    @property
    def is_percent_stacked(self) -> bool:
        return self.__series.chart.chart_pr.grouping == Grouping.PercentStacked

    @property
    def is_standard_deviation(self) -> bool:
        return self.err_val_type == ErrorValueType.StandardDeviation

    @property
    def minus(self) -> DmlChartDimensionData:
        if self.__minus is None:
            self.__minus = DmlChartDimensionData(DmlChartDataSource())

        return self.__minus

    @property
    def minus_values(self) -> DmlChartDimensionData:
        if self.__minus_values is None:
            self.calculate_error_values()

        return self.__minus_values

    @property
    def no_end_cap(self) -> bool:
        return self.__no_end_cap

    @no_end_cap.setter
    def no_end_cap(self, value: bool) -> None:
        self.__no_end_cap = value

    @property
    def plus(self) -> DmlChartDimensionData:
        if self.__plus is None:
            self.__plus = DmlChartDimensionData(DmlChartDataSource())

        return self.__plus

    @property
    def plus_values(self) -> DmlChartDimensionData:
        if self.__plus_values is None:
            self.calculate_error_values()

        return self.__plus_values

    @property
    def render_minus(self) -> bool:
        return self.err_bar_type == ErrorBarType.Both or self.err_bar_type == ErrorBarType.Minus

    @property
    def render_plus(self) -> bool:
        return self.err_bar_type == ErrorBarType.Both or self.err_bar_type == ErrorBarType.Plus

    @property
    def series(self) -> ChartSeries:
        return self.__series

    def set_series(self, series: ChartSeries) -> None:
        self.__series = series

    @property
    def sp_pr(self) -> DmlChartSpPr:
        if self.__sp_pr is None:
            self.__sp_pr = DmlChartSpPr()

        return self.__sp_pr

    @property
    def val(self) -> float:
        return self.__val

    @val.setter
    def val(self, value: float) -> None:
        self.__val = value