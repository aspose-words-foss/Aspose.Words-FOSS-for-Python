from __future__ import annotations

import math
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.axisdirection import AxisDirection
    from aspose.words_foss.model.drawing.charts.core.simpletypes.axisposition import AxisPosition
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.charts.core.dmlchartutil import set_x_axis_opposite_position
    from aspose.words_foss.model.drawing.charts.core.dmlchartutil import set_y_axis_opposite_position
else:
    AxisDirection = _lazy_import(globals(), 'AxisDirection', 'aspose.words_foss.model.drawing.charts.axisdirection', 'AxisDirection')
    AxisPosition = _lazy_import(globals(), 'AxisPosition', 'aspose.words_foss.model.drawing.charts.core.simpletypes.axisposition', 'AxisPosition')
    DmlChartAttrs = _lazy_import(globals(), 'DmlChartAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartattrs', 'DmlChartAttrs')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    set_x_axis_opposite_position = _lazy_import(globals(), 'set_x_axis_opposite_position', 'aspose.words_foss.model.drawing.charts.core.dmlchartutil', 'set_x_axis_opposite_position')
    set_y_axis_opposite_position = _lazy_import(globals(), 'set_y_axis_opposite_position', 'aspose.words_foss.model.drawing.charts.core.dmlchartutil', 'set_y_axis_opposite_position')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.idmlchart3d import IDmlChart3D


class DmlChartPlotArea_partial_part_1:
    @property
    def axes(self) -> list[ChartAxis]:
        return self._DmlChartPlotArea__axes

    def find_axis(self, direction: AxisDirection, returnSecond: bool) -> ChartAxis:
        is_first = True

        for axis in self.axes:
            if axis.direction == direction:
                if (not returnSecond) or (not is_first):
                    return axis

                is_first = False


        return None

    def generate_axis_id(self) -> int:
        axis_id = self._DmlChartPlotArea__last_axis_id
        while True:
            found = False
            axis_id += 1
            for axis in self._DmlChartPlotArea__axes:
                if axis.ax_id == axis_id:
                    found = True
                    break

            if not found:
                break

        self._DmlChartPlotArea__last_axis_id = axis_id
        return axis_id

    def get_height_correction_coeff(self, chart: DmlChart, heightFactor: float) -> float:
        factor = 1.0
        count_categories = 0

        if not chart.is_empty:
            for series in chart.series:
                if count_categories < series.value_count:
                    count_categories = series.value_count

        # If the number of categories is 1, use a special coefficient.
        if count_categories == 1:
            denominator = 2 * heightFactor
            if denominator == 0:
                return math.copysign(math.inf, denominator)
            return 1 / denominator

        chart_3d: IDmlChart3D = chart  # (IDmlChart3D)chart

        if (chart_3d.ax_z is not None) and (not chart.is_surface_3_d_chart):
            from aspose.words_foss.model.drawing.charts.core.dmlchartplotarea import DmlChartPlotArea

            # The 3DAreaChart behavior is slightly different from 3DLineChart and 3DBarChart.
            if chart.chart_type == DmlChartType.Area3DChart:
                factor = DmlChartPlotArea.get_height_factor_area_3_d_chart(chart, heightFactor)
            else:
                factor = self.get_height_factor_3_d(chart, heightFactor, factor)

        return factor

    def get_or_create_secondary_x_axis(self) -> ChartAxis:
        # MS Word treats the first X axis and the first Y axis as primary, and expects them to be
        # linked using the CrossAxis property. The next two axes are secondary and must also be linked.
        secondary_x_axis = self.secondary_x_axis
        if secondary_x_axis is not None:
            return secondary_x_axis

        primary_x_axis = self.primary_x_axis

        secondary_x_axis = primary_x_axis.clone()
        secondary_x_axis.ax_id = self.generate_axis_id()
        set_x_axis_opposite_position(secondary_x_axis, secondary_x_axis.actual_axis_position)

        secondary_y_axis = self.secondary_y_axis
        if secondary_y_axis is not None:
            from aspose.words_foss.model.drawing.charts.core.dmlchartplotarea import DmlChartPlotArea

            DmlChartPlotArea.link_axes(secondary_x_axis, secondary_y_axis)

        self._DmlChartPlotArea__axes.append(secondary_x_axis)
        return secondary_x_axis

    def get_or_create_secondary_y_axis(self) -> ChartAxis:
        secondary_y_axis = self.secondary_y_axis
        if secondary_y_axis is not None:
            return secondary_y_axis

        primary_y_axis = self.primary_y_axis

        secondary_y_axis = primary_y_axis.clone()
        secondary_y_axis.ax_id = self.generate_axis_id()
        set_y_axis_opposite_position(secondary_y_axis, secondary_y_axis.actual_axis_position)

        secondary_x_axis = self.secondary_x_axis
        if secondary_x_axis is not None:
            from aspose.words_foss.model.drawing.charts.core.dmlchartplotarea import DmlChartPlotArea

            DmlChartPlotArea.link_axes(secondary_x_axis, secondary_y_axis)

        self._DmlChartPlotArea__axes.append(secondary_y_axis)
        return secondary_y_axis

    @property
    def has_pie_chart(self) -> bool:
        for chart in self.charts:
            if (not chart.is_empty) and chart.is_pie_chart and (chart.chart_type != DmlChartType.OfPieChart):
                return True

        return False

    def init_axis_direction(self) -> None:
        for chart in self._DmlChartPlotArea__charts:
            if chart.chart_pr.is_property_specified(DmlChartAttrs.AxIdX):
                x_axis_id = int(chart.chart_pr.get_property(DmlChartAttrs.AxIdX))
                x_axis = self.get_axis(x_axis_id)
                if (x_axis is not None) and (x_axis.direction == AxisDirection.Unspecified):
                    x_axis.direction = AxisDirection.X

            if chart.chart_pr.is_property_specified(DmlChartAttrs.AxIdY):
                y_axis_id = int(chart.chart_pr.get_property(DmlChartAttrs.AxIdY))
                y_axis = self.get_axis(y_axis_id)
                if (y_axis is not None) and (y_axis.direction == AxisDirection.Unspecified):
                    y_axis.direction = AxisDirection.Y

            if chart.chart_pr.is_property_specified(DmlChartAttrs.AxIdZ):
                z_axis_id = int(chart.chart_pr.get_property(DmlChartAttrs.AxIdZ))
                z_axis = self.get_axis(z_axis_id)
                if (z_axis is not None) and (z_axis.direction == AxisDirection.Unspecified):
                    z_axis.direction = AxisDirection.Z

        # Let's use axis position as a fallback.
        for axis in self.axes:
            if axis.direction != AxisDirection.Unspecified:
                continue

            axis.direction = (
                AxisDirection.X
                if ((axis.ax_pos == AxisPosition.Bottom) or (axis.ax_pos == AxisPosition.Top))
                else AxisDirection.Y
            )

    @property
    def is_surface_3_d(self) -> bool:
        first_chart = self.first_chart
        return (first_chart is not None) and first_chart.is_surface_3_d_chart

    @property
    def primary_x_axis(self) -> ChartAxis:
        # MS Word treats the first X axis as primary.
        return self.find_axis(AxisDirection.X, False)

    @property
    def primary_y_axis(self) -> ChartAxis:
        # MS Word treats the first Y axis as primary.
        return self.find_axis(AxisDirection.Y, False)

    @property
    def secondary_x_axis(self) -> ChartAxis:
        return self.find_axis(AxisDirection.X, True)

    @property
    def secondary_y_axis(self) -> ChartAxis:
        return self.find_axis(AxisDirection.Y, True)

    @property
    def z_axis(self) -> ChartAxis:
        return self.find_axis(AxisDirection.Z, False)