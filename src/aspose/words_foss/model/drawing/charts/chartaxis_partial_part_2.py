from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlluminancemodulation import DmlLuminanceModulation
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlluminanceoffset import DmlLuminanceOffset
from aspose.words_foss.model.drawing.core.dml.colors.dmlschemecolor import DmlSchemeColor
from aspose.words_foss.model.drawing.core.dml.fills.dmlsolidfill import DmlSolidFill
from aspose.words_foss.model.themes.themecolor import ThemeColor
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.axiscategorytype import AxisCategoryType
    from aspose.words_foss.model.drawing.charts.axiscrosses import AxisCrosses
    from aspose.words_foss.model.drawing.charts.axisorientation import AxisOrientation
    from aspose.words_foss.model.drawing.charts.core.simpletypes.axisposition import AxisPosition
    from aspose.words_foss.model.drawing.charts.axisticklabelposition import AxisTickLabelPosition
    from aspose.words_foss.model.drawing.charts.chartseriestype import ChartSeriesType
    from aspose.words_foss.model.drawing.charts.chartshapetype import ChartShapeType
    from aspose.words_foss.model.drawing.charts.core.dmlchartaxisattrs import DmlChartAxisAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartgridlines import DmlChartGridlines
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.drawing.endcap import EndCap
    from aspose.words_foss.model.drawing.shapelinestyle import ShapeLineStyle
    from aspose.words_foss.model.drawing.charts.core.simpletypes.titleposition import TitlePosition
else:
    AxisCategoryType = _lazy_import(globals(), 'AxisCategoryType', 'aspose.words_foss.model.drawing.charts.axiscategorytype', 'AxisCategoryType')
    AxisCrosses = _lazy_import(globals(), 'AxisCrosses', 'aspose.words_foss.model.drawing.charts.axiscrosses', 'AxisCrosses')
    AxisOrientation = _lazy_import(globals(), 'AxisOrientation', 'aspose.words_foss.model.drawing.charts.axisorientation', 'AxisOrientation')
    AxisPosition = _lazy_import(globals(), 'AxisPosition', 'aspose.words_foss.model.drawing.charts.core.simpletypes.axisposition', 'AxisPosition')
    AxisTickLabelPosition = _lazy_import(globals(), 'AxisTickLabelPosition', 'aspose.words_foss.model.drawing.charts.axisticklabelposition', 'AxisTickLabelPosition')
    ChartSeriesType = _lazy_import(globals(), 'ChartSeriesType', 'aspose.words_foss.model.drawing.charts.chartseriestype', 'ChartSeriesType')
    ChartShapeType = _lazy_import(globals(), 'ChartShapeType', 'aspose.words_foss.model.drawing.charts.chartshapetype', 'ChartShapeType')
    DmlChartAxisAttrs = _lazy_import(globals(), 'DmlChartAxisAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartaxisattrs', 'DmlChartAxisAttrs')
    DmlChartGridlines = _lazy_import(globals(), 'DmlChartGridlines', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartgridlines', 'DmlChartGridlines')
    DmlOutline = _lazy_import(globals(), 'DmlOutline', 'aspose.words_foss.model.drawing.core.dml.outlines.dmloutline', 'DmlOutline')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    EndCap = _lazy_import(globals(), 'EndCap', 'aspose.words_foss.model.drawing.endcap', 'EndCap')
    ShapeLineStyle = _lazy_import(globals(), 'ShapeLineStyle', 'aspose.words_foss.model.drawing.shapelinestyle', 'ShapeLineStyle')
    TitlePosition = _lazy_import(globals(), 'TitlePosition', 'aspose.words_foss.model.drawing.charts.core.simpletypes.titleposition', 'TitlePosition')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis


class ChartAxis_partial_part_2:
    @property
    def actual_axis_position(self) -> AxisPosition:
        # WORDSNET-28193 If ChartEx axis is not "Category" the position should be "left".
        chart = self._ChartAxis__chart
        if chart is not None and chart.is_chart_ex and not self.is_category:
            return AxisPosition.Left

        # If axis crosses perpendicular axis at maximum value and the perpendicular axis' orientation is MinMax,
        # axis position is right or top whatever value of AxPos is set.
        # The same if axis crosses perpendicular axis at minimum value and the perpendicular axis' orientation is MaxMin.
        if (
            (self.crosses == AxisCrosses.Maximum and self.cross_axis.scaling.orientation == AxisOrientation.MinMax)
            or (self.crosses == AxisCrosses.Minimum and self.cross_axis.scaling.orientation == AxisOrientation.MaxMin)
        ):
            if self.ax_pos == AxisPosition.Left:
                return AxisPosition.Right
            if self.ax_pos == AxisPosition.Bottom:
                return AxisPosition.Top

        # And vise versa if axis crosses perpendicular axis at min value and the perpendicular axis' orientation is MinMax,
        # axis position is left or bottom whatever value of AxPos is set.
        # The same if axis crosses perpendicular axis at max value and the perpendicular axis' orientation is MaxMin.
        if (
            (self.crosses == AxisCrosses.Minimum and self.cross_axis.scaling.orientation == AxisOrientation.MinMax)
            or (self.crosses == AxisCrosses.Maximum and self.cross_axis.scaling.orientation == AxisOrientation.MaxMin)
        ):
            if self.ax_pos == AxisPosition.Right:
                return AxisPosition.Left
            if self.ax_pos == AxisPosition.Top:
                return AxisPosition.Bottom

        # WORDSNET-12797 In case of AutoZero position and MinMax orientation of cross axis,
        # right position of axis must be switched to left.
        if (
            self.crosses == AxisCrosses.Automatic
            and self.ax_pos == AxisPosition.Right
            and self.cross_axis.scaling.orientation == AxisOrientation.MinMax
        ):
            return AxisPosition.Left

        return self.ax_pos

    @property
    def are_labels_before(self) -> bool:
        position = self.actual_axis_position
        is_axis_at_lower_left_corner = position == AxisPosition.Left or position == AxisPosition.Bottom

        labels = self.tick_labels.position
        if self.cross_axis.reverse_order:
            are_labels_very_after = labels == AxisTickLabelPosition.Low
            are_labels_very_before = labels == AxisTickLabelPosition.High
        else:
            are_labels_very_after = labels == AxisTickLabelPosition.High
            are_labels_very_before = labels == AxisTickLabelPosition.Low

        return (is_axis_at_lower_left_corner and not are_labels_very_after) or are_labels_very_before

    @property
    def are_tick_labels_visible(self) -> bool:
        return self.tick_labels.position != AxisTickLabelPosition.None_

    @are_tick_labels_visible.setter
    def are_tick_labels_visible(self, value: bool) -> None:
        self.tick_labels.position = AxisTickLabelPosition.Default if value else AxisTickLabelPosition.None_

    @property
    def category_type(self) -> AxisCategoryType:
        if bool(self.chart_axis_pr.get_property(DmlChartAxisAttrs.IsAutoCategoryType)):
            return AxisCategoryType.Automatic
        elif bool(self.chart_axis_pr.get_property(DmlChartAxisAttrs.IsDateCategoryAxis)):
            return AxisCategoryType.Time
        else:
            return AxisCategoryType.Category

    @category_type.setter
    def category_type(self, value: AxisCategoryType) -> None:
        if value == AxisCategoryType.Automatic:
            self.chart_axis_pr.set_property(DmlChartAxisAttrs.IsAutoCategoryType, True)
        elif value == AxisCategoryType.Time:
            self.chart_axis_pr.set_property(DmlChartAxisAttrs.IsAutoCategoryType, False)
            self.chart_axis_pr.set_property(DmlChartAxisAttrs.IsDateCategoryAxis, True)
        elif value == AxisCategoryType.Category:
            self.chart_axis_pr.set_property(DmlChartAxisAttrs.IsAutoCategoryType, False)
            self.chart_axis_pr.set_property(DmlChartAxisAttrs.IsDateCategoryAxis, False)
        else:
            raise ArgumentException(f"Wrong value is specified: {value.name}.")

    @property
    def crosses(self) -> AxisCrosses:
        return AxisCrosses(self.chart_axis_pr.get_property(DmlChartAxisAttrs.Crosses))

    @crosses.setter
    def crosses(self, value: AxisCrosses) -> None:
        self.chart_axis_pr.set_property(DmlChartAxisAttrs.Crosses, value)

    def get_default_grid_lines(self, type: ChartAxis.GridlineType) -> DmlChartGridlines:
        from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis

        outline = DmlOutline()
        outline.width_in_emus = 9525
        outline.end_cap = EndCap.Flat
        outline.compound_line_type = ShapeLineStyle.Single
        outline.stroke_alignment = False

        modifiers = []
        luminance_modulation = DmlLuminanceModulation()
        luminance_modulation.value = 0.15 if type == ChartAxis.GridlineType.Major else 0.05
        modifiers.append(luminance_modulation)
        luminance_offset = DmlLuminanceOffset()
        luminance_offset.value = 0.85 if type == ChartAxis.GridlineType.Major else 0.95
        modifiers.append(luminance_offset)

        color = DmlSchemeColor(ThemeColor.Text1)
        color.color_modifiers = modifiers

        fill = DmlSolidFill()
        fill.color = color
        outline.fill = fill

        gridlines = DmlChartGridlines()
        gridlines.sp_pr.outline = outline

        return gridlines

    def get_relative_font_size(self, chartFontSize: int) -> int:
        # An axis title uses font size defined on the chart without changes.
        return chartFontSize

    @property
    def has_major_gridlines(self) -> bool:
        return self.major_gridlines is not None

    @has_major_gridlines.setter
    def has_major_gridlines(self, value: bool) -> None:
        from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis

        if self.has_major_gridlines == value:
            return

        self.major_gridlines = self.get_default_grid_lines(ChartAxis.GridlineType.Major) if value else None

    @property
    def has_minor_gridlines(self) -> bool:
        return self.minor_gridlines is not None

    @has_minor_gridlines.setter
    def has_minor_gridlines(self, value: bool) -> None:
        from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis

        if self.has_minor_gridlines == value:
            return

        self.minor_gridlines = self.get_default_grid_lines(ChartAxis.GridlineType.Minor) if value else None

    @property
    def hidden(self) -> bool:
        return bool(self.chart_axis_pr.get_property(DmlChartAxisAttrs.Hidden))

    @hidden.setter
    def hidden(self, value: bool) -> None:
        is_changed = self.hidden != value
        self.set_hidden_internal(value)
        if is_changed and not value:
            self._ChartAxis__plot_area.parent_chart_format.dml_chart_space.apply_chart_style(self)

    @property
    def is_date_category_axis(self) -> bool:
        return self.is_category and bool(self.chart_axis_pr.get_property(DmlChartAxisAttrs.IsDateCategoryAxis))

    @property
    def is_vertical(self) -> bool:
        chart = self._ChartAxis__chart
        return (
            self.ax_pos == AxisPosition.Left
            or self.ax_pos == AxisPosition.Right
            or (
                chart is not None
                and chart.is_chart_ex
                and not self.is_category
                and chart.series_type != ChartSeriesType.Funnel
            )
        )

    @property
    def reverse_order(self) -> bool:
        return self.scaling.orientation == AxisOrientation.MaxMin

    @reverse_order.setter
    def reverse_order(self, value: bool) -> None:
        self.scaling.orientation = AxisOrientation.MaxMin if value else AxisOrientation.MinMax

    @property
    def shape_type(self) -> ChartShapeType:
        # Not supported by axis.
        return ChartShapeType.Default

    @shape_type.setter
    def shape_type(self, value: ChartShapeType) -> None:
        # Not supported by axis.
        pass

    @property
    def title_deleted(self) -> bool:
        return (not self._ChartAxis__has_title) or (self.title_internal is None)

    @title_deleted.setter
    def title_deleted(self, value: bool) -> None:
        if self._ChartAxis__has_title == (not value):
            return

        self._ChartAxis__has_title = not value
        if self._ChartAxis__has_title:
            self._ChartAxis__plot_area.parent_chart_format.dml_chart_space.apply_chart_style_to_axis_title(self)

    @property
    def title_position(self) -> TitlePosition:
        position = self.actual_axis_position
        if position == AxisPosition.Top:
            return TitlePosition.Top
        if position == AxisPosition.Bottom:
            return TitlePosition.Bottom
        if position == AxisPosition.Left:
            return TitlePosition.Left
        if position == AxisPosition.Right:
            return TitlePosition.Right
        return TitlePosition.Top