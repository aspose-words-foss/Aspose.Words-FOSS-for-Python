from __future__ import annotations
from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttrendline_partial_part_1 import DmlChartTrendline_partial_part_1

import math
import struct
import sys
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttrendlineattr import DmlChartTrendlineAttr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttrendlinepr import DmlChartTrendlinePr
    from dotnet.drawing import PointF
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    DmlChartTrendlineAttr = _lazy_import(globals(), 'DmlChartTrendlineAttr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttrendlineattr', 'DmlChartTrendlineAttr')
    DmlChartTrendlinePr = _lazy_import(globals(), 'DmlChartTrendlinePr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttrendlinepr', 'DmlChartTrendlinePr')
    PointF = _lazy_import(globals(), 'PointF', 'dotnet.drawing', 'PointF')

if TYPE_CHECKING:
    from aspose.foundation.collections.auto.pointflist import PointFList
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.words_foss.model.drawing.charts.chartseries import ChartSeries
    from aspose.words_foss.model.drawing.charts.core.dmlchartdimensiondata import DmlChartDimensionData
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttrendlinelabel import DmlChartTrendlineLabel
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.model.drawing.charts.core.simpletypes.trendlinetype import TrendlineType


def _to_float32(value: float) -> float:
    if math.isnan(value) or math.isinf(value):
        return value
    try:
        return struct.unpack("<f", struct.pack("<f", value))[0]
    except OverflowError:
        return math.copysign(math.inf, value)


def _pow(x: float, y: int) -> float:
    try:
        return math.pow(x, y)
    except OverflowError:
        return -math.inf if x < 0 and y % 2 == 1 else math.inf


class DmlChartTrendline(DmlChartTrendline_partial_part_1, DmlExtensionListSource):
    __unexpected_trendline_type_message: str = "Unexpected TrendlineType"

    def __init__(self) -> None:
        super().__init__()
        self.__coefficients: list[list[float]] = None
        self.__trendline_pr: DmlChartTrendlinePr = DmlChartTrendlinePr()
        self.__series: ChartSeries = None
        self.__x_values: DmlChartDimensionData = None
        self.__y_values: DmlChartDimensionData = None
        self.__prepared_points: PointFList = None
        self.__points: PointFList = None
        self.__min_value_x: float = sys.float_info.max
        self.__max_value_x: float = -sys.float_info.max

    @property
    def backward(self) -> float:
        return float(self.__trendline_pr.get_property(DmlChartTrendlineAttr.Backward))

    @backward.setter
    def backward(self, value: float) -> None:
        self.__trendline_pr.set_property(DmlChartTrendlineAttr.Backward, value)

    @overload
    @staticmethod
    def calculate_coeff(points: PointFList, degree: int, intercept: float, /) -> list[list[float]]: ...
    @overload
    @staticmethod
    def calculate_coeff(points: PointFList, degree: int, /) -> list[list[float]]: ...
    @staticmethod
    def calculate_coeff(points: PointFList, degree: int, intercept: float = ..., /) -> list[list[float]]:
        if intercept is ...:
            x = DmlChartTrendline.make_xmatrix(points, degree)
            y = DmlChartTrendline.make_ymatrix(points)
            xt = DmlChartTrendline.transpose_matrix(x)
            xtx = DmlChartTrendline.multiply_matrices(xt, x)
            xt_invert = DmlChartTrendline.gaus_j(xtx)
            xty = DmlChartTrendline.multiply_matrices(xt, y)
            coeff_matrix = DmlChartTrendline.multiply_matrices(xt_invert, xty)
            return coeff_matrix

        coeffs = DmlChartTrendline.calculate_coeff(points, degree)

        if math.isnan(intercept):
            return coeffs

        b = coeffs[0][0]

        # We cannot calculate coefficients with 100% precision. Use 0.001% of y values range as tolerance.
        precision = 1e+5
        tolerance = DmlChartTrendline.calculate_range_y(points) / precision

        # WORDSNET-24353 Provide the epsilon as minimum precision (if series is a horizontal line - delta y is zero).
        tolerance = max(5e-324, tolerance)

        # Add intercept point.
        points.add(PointF(0.0, intercept))
        iterations_count = 0

        # WORDSNET-26954 In some cases the coefficients do not change. To avoid hanging set the maximum number of
        # iterations.
        while not mathutil.are_equal(b, intercept, tolerance) and (iterations_count <= precision):
            # Do not include intercept point.
            for i in range(points.count - 1):
                x = points[i].x
                y = 0.0

                for d in range(degree):
                    y = _to_float32(y + _to_float32(coeffs[d][0] * _pow(x, d)))

                points[i] = PointF(x, y)

            # Use trendline points plus (0, intercept) point for the next iteration.
            coeffs = DmlChartTrendline.calculate_coeff(points, degree)
            b = coeffs[0][0]
            iterations_count += 1

        # Reset first coefficient to intercept value.
        coeffs[0][0] = intercept

        return coeffs

    @staticmethod
    def calculate_range_y(points: PointFList) -> float:
        max_y = 0.0
        min_y = 0.0
        for i in range(points.count):
            point = points[i]
            max_y = max(point.y, max_y)
            min_y = min(point.y, min_y)

        delta_y = max_y - min_y
        return delta_y

    @property
    def disp_eq(self) -> bool:
        return bool(self.__trendline_pr.get_property(DmlChartTrendlineAttr.DispEq))

    @disp_eq.setter
    def disp_eq(self, value: bool) -> None:
        self.__trendline_pr.set_property(DmlChartTrendlineAttr.DispEq, value)

    @property
    def disp_r_sqr(self) -> bool:
        return bool(self.__trendline_pr.get_property(DmlChartTrendlineAttr.DispRSqr))

    @disp_r_sqr.setter
    def disp_r_sqr(self, value: bool) -> None:
        self.__trendline_pr.set_property(DmlChartTrendlineAttr.DispRSqr, value)

    @staticmethod
    def empty_matrix(m: int, n: int) -> list[list[float]]:
        return [[0.0] * n for _ in range(m)]

    @property
    def extensions(self) -> StringToObjDictionary[DmlExtension]:
        return self.__trendline_pr.get_property(DmlChartTrendlineAttr.Extensions)

    @extensions.setter
    def extensions(self, value: StringToObjDictionary[DmlExtension]) -> None:
        self.__trendline_pr.set_property(DmlChartTrendlineAttr.Extensions, value)

    @property
    def forward(self) -> float:
        return float(self.__trendline_pr.get_property(DmlChartTrendlineAttr.Forward))

    @forward.setter
    def forward(self, value: float) -> None:
        self.__trendline_pr.set_property(DmlChartTrendlineAttr.Forward, value)

    @staticmethod
    def gaus_j(matrix: list[list[float]]) -> list[list[float]]:
        # Build Identity matrix to do row operations on, this will become inverted matrix
        result = DmlChartTrendline.identity_matrix(len(matrix))

        for r in range(len(matrix)):
            # Divide each element on the diagonal by itself,
            # making the new diagonal elements all = 1, so we never divide by 0.
            divider = 0.0

            # While our divider is 0, cant divide by 0.
            while mathutil.is_zero(divider):
                # Divider is now equals to element r,r in original matrix
                divider = matrix[r][r]
                # In case the element r is 0, so we don't divide by 0
                if mathutil.is_zero(divider):
                    for t in range(len(matrix)):
                        if mathutil.is_zero(matrix[r][r]):
                            # We add rows till we don't have 0 elements
                            for elem in range(len(matrix)):
                                matrix[r][elem] = matrix[r][elem] + matrix[t][elem]

            for n in range(len(matrix)):
                # Divide element by divider
                matrix[r][n] = matrix[r][n] / divider
                # Do the same for the identity matrix that's getting transformed, output matrix
                result[r][n] = result[r][n] / divider

            for row in range(len(matrix)):
                if row != r:
                    multi = matrix[row][r] / matrix[r][r]
                    for col in range(len(matrix[0])):
                        # Subtract columns
                        matrix[row][col] = matrix[row][col] - (multi * matrix[r][col])
                        # Subtract columns for new matrix as well
                        result[row][col] = result[row][col] - (multi * result[r][col])

        return result

    @staticmethod
    def identity_matrix(m: int) -> list[list[float]]:
        n = m
        result = DmlChartTrendline.empty_matrix(m, n)

        for i in range(m):
            result[i][i] = 1.0

        return result

    @property
    def intercept(self) -> float:
        return float(self.__trendline_pr.get_property(DmlChartTrendlineAttr.Intercept))

    @intercept.setter
    def intercept(self, value: float) -> None:
        self.__trendline_pr.set_property(DmlChartTrendlineAttr.Intercept, value)

    @staticmethod
    def make_xmatrix(points: PointFList, degree: int) -> list[list[float]]:
        x_matrix = DmlChartTrendline.empty_matrix(points.count, degree)
        for row in range(points.count):
            # The new Xmatrix elements are the X point to the power of the column value.
            # powers = 0,1,2, ... ,amount of x points - 1
            for col in range(degree):
                x_matrix[row][col] = _pow(points[row].x, col)

        return x_matrix

    @staticmethod
    def make_ymatrix(points: PointFList) -> list[list[float]]:
        y_matrix = DmlChartTrendline.empty_matrix(points.count, 1)
        for row in range(points.count):
            y_matrix[row][0] = points[row].y

        return y_matrix

    @staticmethod
    def multiply_matrices(a: list[list[float]], b: list[list[float]]) -> list[list[float]]:
        result = DmlChartTrendline.empty_matrix(len(a), len(b[0]))

        for i in range(len(result)):
            for j in range(len(result[0])):
                for k in range(len(b)):
                    result[i][j] += a[i][k] * b[k][j]

        return result

    @property
    def name(self) -> str:
        return self.__trendline_pr.get_property(DmlChartTrendlineAttr.Name)

    @name.setter
    def name(self, value: str) -> None:
        self.__trendline_pr.set_property(DmlChartTrendlineAttr.Name, value)

    @property
    def order(self) -> int:
        return int(self.__trendline_pr.get_property(DmlChartTrendlineAttr.Order))

    @order.setter
    def order(self, value: int) -> None:
        if 2 <= value <= 6:
            self.__trendline_pr.set_property(DmlChartTrendlineAttr.Order, value)

    @property
    def period(self) -> int:
        return int(self.__trendline_pr.get_property(DmlChartTrendlineAttr.Period))

    @period.setter
    def period(self, value: int) -> None:
        if 2 <= value <= 255:
            self.__trendline_pr.set_property(DmlChartTrendlineAttr.Period, value)

    @property
    def series(self) -> ChartSeries:
        return self.__series

    def set_series(self, series: ChartSeries) -> None:
        self.__series = series

    @property
    def sp_pr(self) -> DmlChartSpPr:
        if self.__trendline_pr.get_property(DmlChartTrendlineAttr.SpPr) is None:
            self.__trendline_pr.set_property(DmlChartTrendlineAttr.SpPr, DmlChartSpPr())

        return self.__trendline_pr.get_property(DmlChartTrendlineAttr.SpPr)

    @staticmethod
    def transpose_matrix(sourceMatrix: list[list[float]]) -> list[list[float]]:
        result = DmlChartTrendline.empty_matrix(len(sourceMatrix[0]), len(sourceMatrix))

        for i in range(len(sourceMatrix)):
            for j in range(len(sourceMatrix[0])):
                result[j][i] = sourceMatrix[i][j]

        return result

    @property
    def trendline_lbl(self) -> DmlChartTrendlineLabel:
        return self.__trendline_pr.get_property(DmlChartTrendlineAttr.TrendlineLbl)

    @trendline_lbl.setter
    def trendline_lbl(self, value: DmlChartTrendlineLabel) -> None:
        self.__trendline_pr.set_property(DmlChartTrendlineAttr.TrendlineLbl, value)

    @property
    def trendline_pr(self) -> DmlChartTrendlinePr:
        return self.__trendline_pr

    @property
    def trendline_type(self) -> TrendlineType:
        return self.__trendline_pr.get_property(DmlChartTrendlineAttr.TrendlineType)

    @trendline_type.setter
    def trendline_type(self, value: TrendlineType) -> None:
        self.__trendline_pr.set_property(DmlChartTrendlineAttr.TrendlineType, value)