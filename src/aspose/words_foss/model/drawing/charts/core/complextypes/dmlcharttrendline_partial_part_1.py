from __future__ import annotations

import copy
import math
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.collections.auto.pointflist import PointFList
    from dotnet.drawing import PointF
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatasource import DmlChartDataSource
    from aspose.words_foss.model.drawing.charts.core.dmlchartdimensiondata import DmlChartDimensionData
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdummyvalue import DmlChartDummyValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumvalue import DmlChartNumValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue import DmlChartValue
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection import DmlChartValueCollection
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype import DmlChartValueType
    from aspose.words_foss.model.drawing.charts.core.simpletypes.trendlinetype import TrendlineType
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    PointFList = _lazy_import(globals(), 'PointFList', 'aspose.foundation.collections.auto.pointflist', 'PointFList')
    PointF = _lazy_import(globals(), 'PointF', 'dotnet.drawing', 'PointF')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    DmlChartDataSource = _lazy_import(globals(), 'DmlChartDataSource', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatasource', 'DmlChartDataSource')
    DmlChartDimensionData = _lazy_import(globals(), 'DmlChartDimensionData', 'aspose.words_foss.model.drawing.charts.core.dmlchartdimensiondata', 'DmlChartDimensionData')
    DmlChartDummyValue = _lazy_import(globals(), 'DmlChartDummyValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdummyvalue', 'DmlChartDummyValue')
    DmlChartNumValue = _lazy_import(globals(), 'DmlChartNumValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumvalue', 'DmlChartNumValue')
    DmlChartValue = _lazy_import(globals(), 'DmlChartValue', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalue', 'DmlChartValue')
    DmlChartValueCollection = _lazy_import(globals(), 'DmlChartValueCollection', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection', 'DmlChartValueCollection')
    DmlChartValueType = _lazy_import(globals(), 'DmlChartValueType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype', 'DmlChartValueType')
    TrendlineType = _lazy_import(globals(), 'TrendlineType', 'aspose.words_foss.model.drawing.charts.core.simpletypes.trendlinetype', 'TrendlineType')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttrendline import DmlChartTrendline


def _math_log(value: float) -> float:
    # System.Math.Log: -Infinity at zero, NaN below zero; math.log raises there.
    if value == 0:
        return -math.inf
    if value < 0:
        return math.nan
    return math.log(value)


def _math_exp(value: float) -> float:
    # System.Math.Exp: Infinity on overflow; math.exp raises there.
    try:
        return math.exp(value)
    except OverflowError:
        return math.inf


def _math_pow(x: float, y: float) -> float:
    # System.Math.Pow: the IEEE results that math.pow raises on.
    try:
        return math.pow(x, y)
    except OverflowError:
        odd = float(y).is_integer() and int(y) % 2 == 1
        return -math.inf if (x < 0 and odd) else math.inf
    except ValueError:
        if x == 0:
            return math.inf
        return math.nan


def _math_min(a: float, b: float) -> float:
    # System.Math.Min: NaN wins over any other value.
    if math.isnan(a):
        return a
    if math.isnan(b):
        return b
    return a if a <= b else b


def _math_max(a: float, b: float) -> float:
    # System.Math.Max: NaN wins over any other value.
    if math.isnan(a):
        return a
    if math.isnan(b):
        return b
    return a if a >= b else b


def _divide(numerator: float, denominator: float) -> float:
    # Double division as C# does it: a zero divisor gives an infinity or NaN.
    if denominator == 0:
        if numerator == 0 or math.isnan(numerator):
            return math.nan
        negative = (numerator < 0) != (math.copysign(1.0, denominator) < 0)
        return -math.inf if negative else math.inf
    return numerator / denominator


def _sort_key(value):
    # Array.Sort: null and NaN values sort first, the rest by their value.
    if value is None or math.isnan(value.value):
        return (0, 0.0)
    return (1, value.value)


class DmlChartTrendline_partial_part_1:

    def add_point(self, x: float, coeffs: list[list[float]], order: int) -> None:
        y = self.calculate_y_value(x, coeffs, order)
        self._DmlChartTrendline__y_values.data.add_value(
            DmlChartNumValue(self._DmlChartTrendline__points.count, y))
        self._DmlChartTrendline__points.add(PointF(x, y))

    def are_x_values_same(self) -> bool:
        prev = None
        for value in self._DmlChartTrendline__series.ordered_x_values_array:
            if prev is not None and not mathutil.are_equal(value.value, prev.value):
                return False
            prev = value
        return True

    def calculate_y_value(self, x: float, coeffs: list[list[float]], order: int) -> float:
        trendline_type = self.trendline_type
        if trendline_type in (TrendlineType.Linear, TrendlineType.Polynomial):
            y = 0.0
            for degree in range(order + 1):
                y += coeffs[degree][0] * _math_pow(x, degree)
            return y
        if trendline_type == TrendlineType.Logarithmic:
            a = coeffs[1][0]
            b = coeffs[0][0]
            # If X is zero Log(0)->-Infinity, we cannot use this value for further calculation.
            # 0.9b is an experimental value, which gives the result close to MS.
            return b * 0.9 if mathutil.is_zero(x) else a * _math_log(x) + b
        if trendline_type == TrendlineType.Exponential:
            # If intercept is set to zero, set both coefficients to zero,
            # because we cannot get logarithm of such intercept for further calculation. MS Word does the same.
            zero_intercept = mathutil.is_zero(self.intercept)
            a = 0.0 if zero_intercept else _math_exp(coeffs[0][0])
            b = 0.0 if zero_intercept else coeffs[1][0]
            return a * _math_exp(b * x)
        if trendline_type == TrendlineType.Power:
            a = _math_exp(coeffs[0][0])
            b = coeffs[1][0]
            # If X is zero, x^b = 0, but MS seems to use 1.2a value. so do the same.
            return a * 1.2 if mathutil.is_zero(x) else a * _math_pow(x, b)
        from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttrendline import DmlChartTrendline
        raise ArgumentException(DmlChartTrendline._DmlChartTrendline__unexpected_trendline_type_message)

    def clone(self) -> DmlChartTrendline:
        # It is not required to clone x and y values and points, they all are filled on demand using series values.
        lhs = copy.copy(self)
        lhs._DmlChartTrendline__trendline_pr = self._DmlChartTrendline__trendline_pr.clone()
        lhs._DmlChartTrendline__x_values = None
        lhs._DmlChartTrendline__y_values = None
        lhs._DmlChartTrendline__points = None
        return lhs

    @property
    def coefficients(self) -> list[list[float]]:
        return self._DmlChartTrendline__coefficients

    @property
    def is_valid(self) -> bool:
        # MS Word does not render Power and Logarithmic trendlines for values less than or equals zero (invalid values.)
        # It makes no sense to create a trend line if all X-values are the same or the number of values is less than 2
        # or if Y-values are empty.
        ordered = self.ordered_source_x_values
        trendline_type = self.trendline_type
        not_power_or_logarithmic = (trendline_type != TrendlineType.Power) and (trendline_type != TrendlineType.Logarithmic)
        return (len(ordered) > 1
                and self._DmlChartTrendline__series.y.data.last_non_empty_value_index > 0
                and not self.are_x_values_same()
                and (not_power_or_logarithmic or ordered[0].float_value > 0))

    @property
    def ordered_source_x_values(self) -> list[DmlChartValue]:
        return self._DmlChartTrendline__series.ordered_x_values_array

    @property
    def points(self) -> PointFList:
        if self._DmlChartTrendline__points is None:
            self.prepare()
        return self._DmlChartTrendline__points

    def prepare(self) -> None:
        self.prepare_x_values()

        trendline_type = self.trendline_type
        if trendline_type == TrendlineType.Exponential:
            self.prepare_exponential()
        elif trendline_type == TrendlineType.Logarithmic:
            self.prepare_logarithmic()
        elif trendline_type == TrendlineType.MovingAverage:
            self.prepare_moving_average()
        elif trendline_type in (TrendlineType.Linear, TrendlineType.Polynomial):
            self.prepare_polynomial()
        elif trendline_type == TrendlineType.Power:
            self.prepare_power()
        else:
            from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttrendline import DmlChartTrendline
            raise ArgumentException(DmlChartTrendline._DmlChartTrendline__unexpected_trendline_type_message)

    def prepare_date_x_values(self) -> None:
        if not self._DmlChartTrendline__series.x.is_date:
            raise ArgumentException("Date values are expected.")

        self.set_x_values_extremums()
        # WORDSNET-21968 Use the number of non-empty points.
        index = self.prepare_x_values_get_last_index(0)
        format_code = self._DmlChartTrendline__series.x.data.format_code

        # Only forward is taken in account, MS Word does not allow to specify backward for dates.
        self._DmlChartTrendline__x_values.data.value_count = index + mathutil.double_to_int(self.forward)

        step = _divide(self._DmlChartTrendline__max_value_x - self._DmlChartTrendline__min_value_x, index)

        i = index
        while i < self._DmlChartTrendline__x_values.data.value_count:
            self._DmlChartTrendline__max_value_x += step
            self._DmlChartTrendline__x_values.data.add_value(
                DmlChartNumValue(i, self._DmlChartTrendline__max_value_x, format_code))
            i += 1

    def prepare_exponential(self) -> None:
        from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttrendline import DmlChartTrendline
        self._DmlChartTrendline__coefficients = DmlChartTrendline.empty_matrix(2, 1)

        # If intercept is set to zero, we do not calculate coefficients, because they should be set to zero.
        # We process this situation later in PrepareTrendlineCore method.
        intercept = self.intercept
        if not mathutil.is_zero(intercept):
            # Use logarithm of intercept for further calculation.
            log_intercept = math.nan if math.isnan(intercept) else _math_log(intercept)
            self._DmlChartTrendline__coefficients = DmlChartTrendline.calculate_coeff(
                self.prepared_points, 2, log_intercept)

        self.prepare_trendline_core(0)

    def prepare_logarithmic(self) -> None:
        from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttrendline import DmlChartTrendline
        self._DmlChartTrendline__coefficients = DmlChartTrendline.calculate_coeff(self.prepared_points, 2)
        self.prepare_trendline_core(0)

    def prepare_moving_average(self) -> None:
        # WORDSNET-13140 Do not reset calculated X values with values from series.
        # Values from series might be empty, that causes the exception.
        self._DmlChartTrendline__y_values = self._DmlChartTrendline__series.y
        self._DmlChartTrendline__points = self.prepared_points

    def prepare_num_x_values(self) -> None:
        # First calculate minimum and maximum series x values.
        self.set_x_values_extremums()
        series = self._DmlChartTrendline__series

        # Calculate approximate step between x values.
        step = _divide(self._DmlChartTrendline__max_value_x - self._DmlChartTrendline__min_value_x, series.value_count)

        # Subtract backward from actual minimum and add forward to actual maximum.
        # This way we get forecast minimum and maximum values.
        forecast_min = self._DmlChartTrendline__min_value_x - self.backward
        forecast_max = self._DmlChartTrendline__max_value_x + self.forward

        # If trendline is Power or Logarithmic, minimum value cannot be less than zero.
        # If such situation occurs, add minimum absolute value to maximum value and reset minimum to zero.
        # It seems MS Word does the same.
        trendline_type = self.trendline_type
        if (trendline_type == TrendlineType.Power or trendline_type == TrendlineType.Logarithmic) and forecast_min < 0:
            forecast_max += abs(forecast_min)
            forecast_min = 0.0

        # Set start index to zero and current value to forecast minimum.
        index = 0
        current = forecast_min

        # Add backward forecast values if required.
        # WORDSNET-13836 If X step is zero (vertical line in scatter chart),
        # it is impossible to process Forward and Backward. So simply ignore them.
        if not mathutil.is_zero(step):
            while current < self._DmlChartTrendline__min_value_x:
                self._DmlChartTrendline__x_values.data.add_value(DmlChartDummyValue(index, current))
                index += 1
                current += step

        index = self.prepare_x_values_get_last_index(index)

        # Add forward forecast values if required.
        # WORDSNET-13836 If X step is zero (vertical line in scatter chart),
        # it is impossible to process Forward and Backward. So simply ignore them.
        if not mathutil.is_zero(step):
            current = self._DmlChartTrendline__max_value_x
            while current < forecast_max or (not mathutil.is_zero(self.forward) and mathutil.are_equal(current, forecast_max)):
                self._DmlChartTrendline__x_values.data.add_value(DmlChartDummyValue(index, current))
                index += 1
                current += step

        self._DmlChartTrendline__x_values.data.value_count = index

    def prepare_points(self) -> None:
        points = PointFList()
        prev_x = math.nan
        prev_y = math.nan
        count_identical_x = 1
        ordered = self.ordered_source_x_values

        for i in range(len(ordered)):
            x = ordered[i]

            if DmlChartValue.is_null_or_na_n(x):
                continue

            y = self._DmlChartTrendline__series.y.get_value(x.index)

            if DmlChartValue.is_null_or_na_n(y):
                continue

            # In case of date X, we use index as a value. It seems MS Word does the same.
            # This will allow us to get correct equation of trendline.
            x_value = float(i + 1) if self.x_values.is_date else x.float_value
            y_value = y.float_value
            trendline_type = self.trendline_type

            if trendline_type == TrendlineType.Exponential:
                # We linearize y=a*e^(b*x) equation and get ln(y)=ln(a) + b*x equation.
                # Then find ln(a) and b coefficients the same way as we do for linear trendline.
                point = PointF(x_value, _math_log(y_value))
            elif trendline_type == TrendlineType.Logarithmic:
                # We can consider equation y=a*ln(x)+b as linear function y=f(ln(x)).
                point = PointF(_math_log(x_value), y_value)
            elif trendline_type in (TrendlineType.Linear, TrendlineType.Polynomial, TrendlineType.MovingAverage):
                if prev_x == x_value:
                    prev_y += y_value
                    count_identical_x += 1
                else:
                    if count_identical_x > 1:
                        self.set_average_y_for_identical_x_linear(points, prev_x, prev_y / count_identical_x)

                    count_identical_x = 1
                    prev_y = y_value

                point = PointF(x_value, y_value)
            elif trendline_type == TrendlineType.Power:
                # Power trendline is represented by y=a*x^b equation. It can be linearized as ln(y)=ln(a)+b*ln(x)
                point = PointF(_math_log(x_value), _math_log(y_value))
            else:
                from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttrendline import DmlChartTrendline
                raise ArgumentException(DmlChartTrendline._DmlChartTrendline__unexpected_trendline_type_message)

            prev_x = x_value
            points.add(point)

        self._DmlChartTrendline__prepared_points = points

    def prepare_polynomial(self) -> None:
        from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttrendline import DmlChartTrendline
        prepared = self.prepared_points
        order = self.order if self.order < prepared.count else max(2, prepared.count - 1)

        # Order of linear trendline is 1.
        if self.trendline_type == TrendlineType.Linear:
            order = 1

        self._DmlChartTrendline__coefficients = DmlChartTrendline.calculate_coeff(prepared, order + 1, self.intercept)
        self.prepare_trendline_core(order)

    def prepare_power(self) -> None:
        self.prepare_logarithmic()

    def prepare_string_x_values(self) -> None:
        value_type = self.x_value_type
        if value_type != DmlChartValueType.String and value_type != DmlChartValueType.MultiLvlString:
            raise ArgumentException("String value type is expected.")

        # Copy original values into x values collection.
        series = self._DmlChartTrendline__series
        for i in range(series.value_count):
            self._DmlChartTrendline__x_values.data.add_value(series.x.get_value(i).clone())

        # Increase number of points if forecast is specified.
        # In this case if there is no value for specified index, data source will return dummy value.
        # Backward is not taken in account here (Ms Word does not allow to specify backward for string values axis).
        self._DmlChartTrendline__x_values.data.value_count = (
            series.value_count + mathutil.double_to_int(self.forward))

    def prepare_trendline_core(self, order: int) -> None:
        # Lets take one more X point between known X points.
        point_count = self._DmlChartTrendline__x_values.data.value_count * 2 - 1

        # Init y values source. These values will be used for adjusting axis.
        self._DmlChartTrendline__y_values = DmlChartDimensionData(DmlChartDataSource())
        self._DmlChartTrendline__y_values.values = DmlChartValueCollection(DmlChartValueType.Numeric)
        self._DmlChartTrendline__y_values.values.value_count = point_count

        is_date = self._DmlChartTrendline__x_values.is_date
        self._DmlChartTrendline__points = PointFList(point_count)

        # WORDSNET-17004 The values of the trend line can be unsorted. But for rendering of the trend line, the values
        # should be sorted in ascending order.
        sorted_x_values = sorted(self._DmlChartTrendline__x_values.data.to_array(), key=_sort_key)

        for i in range(len(sorted_x_values)):
            x1 = sorted_x_values[i]

            if DmlChartValue.is_null_or_na_n(x1):
                continue

            # If value is date, we use index instead of actual float value.
            x = float(i + 1) if is_date else x1.float_value
            self.add_point(x, self._DmlChartTrendline__coefficients, order)

            if i < len(sorted_x_values) - 1:
                x2 = sorted_x_values[i + 1]
                # If value is date, we use index instead of actual float value.
                x = (i + 1.5) if is_date else (x1.float_value + x2.float_value) / 2
                self.add_point(x, self._DmlChartTrendline__coefficients, order)

    def prepare_x_values(self) -> None:
        if self._DmlChartTrendline__x_values is not None:
            return

        x_value_type = self.x_value_type
        self._DmlChartTrendline__x_values = DmlChartDimensionData(DmlChartDataSource())
        self._DmlChartTrendline__x_values.values = DmlChartValueCollection(x_value_type)

        if x_value_type == DmlChartValueType.String or x_value_type == DmlChartValueType.MultiLvlString:
            self.prepare_string_x_values()
        elif self._DmlChartTrendline__series.x.is_date:
            self.prepare_date_x_values()
        else:
            self.prepare_num_x_values()

    def prepare_x_values_get_last_index(self, startIndex: int) -> int:
        index = startIndex
        format_code = self._DmlChartTrendline__series.x.data.format_code
        ordered = self.ordered_source_x_values

        for i in range(len(ordered)):
            x = ordered[i]

            if DmlChartValue.is_null_or_na_n(x):
                continue

            src_num = x if isinstance(x, DmlChartNumValue) else None
            actual_format_code = format_code if src_num is None else src_num.format_code
            self._DmlChartTrendline__x_values.data.add_value(
                DmlChartNumValue(index, x.value, actual_format_code))
            index += 1

        return index

    @property
    def prepared_points(self) -> PointFList:
        if self._DmlChartTrendline__prepared_points is None:
            self.prepare_points()
        return self._DmlChartTrendline__prepared_points

    @staticmethod
    def set_average_y_for_identical_x_linear(points: PointFList, x: float, averageY: float) -> None:
        for i in range(points.count):
            if mathutil.are_equal(points[i].x, x):
                points[i] = PointF(x, averageY)

    def set_x_values_extremums(self) -> None:
        series = self._DmlChartTrendline__series
        for i in range(series.value_count):
            x = series.x.get_value(i)

            if DmlChartValue.is_null_or_na_n(x):
                continue

            self._DmlChartTrendline__min_value_x = _math_min(self._DmlChartTrendline__min_value_x, x.value)
            self._DmlChartTrendline__max_value_x = _math_max(self._DmlChartTrendline__max_value_x, x.value)

    @property
    def x_value_type(self) -> DmlChartValueType:
        data = self._DmlChartTrendline__series.x.data
        return DmlChartValueType.String if data is None else data.value_type

    @property
    def x_values(self) -> DmlChartDimensionData:
        # Init x values on demand.
        if self._DmlChartTrendline__x_values is None:
            self.prepare()
        return self._DmlChartTrendline__x_values

    @property
    def y_values(self) -> DmlChartDimensionData:
        # Init y values on demand.
        if self._DmlChartTrendline__y_values is None:
            self.prepare()
        return self._DmlChartTrendline__y_values