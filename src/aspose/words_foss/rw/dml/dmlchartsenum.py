from __future__ import annotations
from aspose.words_foss.rw.dml.dmlchartsenum_partial_part_1 import axis_position_to_dml, bar_direction_to_dml, built_in_unit_to_dml, cross_between_to_dml, crosses_to_dml, data_label_position_to_dml, dml_to_axis_position, dml_to_bar_direction, dml_to_built_in_unit, dml_to_cross_between, dml_to_crosses, dml_to_data_label_position, dml_to_grouping, grouping_to_dml
from aspose.words_foss.rw.dml.dmlchartsenum_partial_part_2 import axis_orientation_to_dml, dimension_type_to_dml, display_blanks_as_to_dml, dml_to_axis_orientation, dml_to_dimension_type, dml_to_display_blanks_as, dml_to_error_bar_direction, dml_to_error_bar_type, dml_to_error_value_type, dml_to_formula_direction, dml_to_interval_closed_side, dml_to_label_alignment, dml_to_layout_mode, dml_to_layout_target, dml_to_legend_position, dml_to_of_pie_type, dml_to_page_setup_orientation, dml_to_parent_label_layout, dml_to_picture_format, dml_to_position_alignment, dml_to_quartile_method, dml_to_radar_style, dml_to_region_label_layout, dml_to_scatter_style, dml_to_series_layout, dml_to_shape, dml_to_side_position, dml_to_size_represents, dml_to_split_type, dml_to_tick_label_position, dml_to_tick_mark, dml_to_time_unit, dml_to_trendline_type, error_bar_direction_to_dml, error_bar_type_to_dml, error_value_type_to_dml, formula_direction_to_dml, interval_closed_side_to_dml, label_alignment_to_dml, layout_mode_to_dml, layout_target_to_dml, legend_position_to_dml, of_pie_type_to_dml, parent_label_layout_to_dml, picture_format_to_dml, position_alignment_to_dml, quartile_method_to_dml, radar_style_to_dml, region_label_layout_to_dml, scatter_style_to_dml, series_layout_to_dml, shape_to_dml, side_position_to_dml, size_represents_to_dml, split_type_to_dml, tick_label_position_to_dml, tick_mark_to_dml, time_unit_to_dml, trendline_type_to_dml
from typing import Any

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.dmlchartsenum_partial_part_2 import page_setup_orientation_to_dml
    from aspose.foundation.collections.bidirectionalmaps.stringtointbidirectionalmap import StringToIntBidirectionalMap
    from aspose.words_foss.rw.dml.dmlenumutil import init_hashtable_with_values
    from aspose.words_foss.model.drawing.charts.core.simpletypes.axisposition import AxisPosition
    from aspose.words_foss.model.drawing.charts.core.simpletypes.bardirection import BarDirection
    from aspose.words_foss.model.drawing.charts.core.simpletypes.grouping import Grouping
    from aspose.words_foss.model.drawing.charts.core.simpletypes.crossbetween import CrossBetween
    from aspose.words_foss.model.drawing.charts.axiscrosses import AxisCrosses
    from aspose.words_foss.model.drawing.charts.core.simpletypes.displayblanksas import DisplayBlanksAs
    from aspose.words_foss.model.drawing.charts.core.simpletypes.errorbardirection import ErrorBarDirection
    from aspose.words_foss.model.drawing.charts.core.simpletypes.errorbartype import ErrorBarType
    from aspose.words_foss.model.drawing.charts.core.simpletypes.labelalignment import LabelAlignment
    from aspose.words_foss.model.drawing.charts.core.simpletypes.layoutmode import LayoutMode
    from aspose.words_foss.model.drawing.charts.core.simpletypes.layouttarget import LayoutTarget
    from aspose.words_foss.model.drawing.charts.legendposition import LegendPosition
    from aspose.words_foss.model.drawing.charts.markersymbol import MarkerSymbol
    from aspose.words_foss.model.drawing.charts.core.simpletypes.ofpietype import OfPieType
    from aspose.words_foss.model.drawing.charts.axisorientation import AxisOrientation
    from aspose.words_foss.model.drawing.charts.core.simpletypes.pagesetuporientation import PageSetupOrientation
    from aspose.words_foss.model.drawing.charts.core.simpletypes.pictureformat import PictureFormat
    from aspose.words_foss.model.drawing.charts.core.simpletypes.radarstyle import RadarStyle
    from aspose.words_foss.model.drawing.charts.core.simpletypes.sizerepresents import SizeRepresents
    from aspose.words_foss.model.drawing.charts.core.simpletypes.splittype import SplitType
    from aspose.words_foss.model.drawing.charts.axistickmark import AxisTickMark
    from aspose.words_foss.model.drawing.charts.axistimeunit import AxisTimeUnit
    from aspose.words_foss.model.drawing.charts.core.simpletypes.formuladirection import FormulaDirection
    from aspose.words_foss.model.drawing.charts.core.simpletypes.sideposition import SidePosition
    from aspose.words_foss.model.drawing.charts.core.simpletypes.positionalignment import PositionAlignment
    from aspose.words_foss.model.drawing.charts.core.simpletypes.regionlabellayout import RegionLabelLayout
    from aspose.words_foss.model.drawing.charts.core.simpletypes.parentlabellayout import ParentLabelLayout
    from aspose.words_foss.model.drawing.charts.core.simpletypes.intervalclosedside import IntervalClosedSide
    from aspose.words_foss.model.drawing.charts.core.simpletypes.quartilemethod import QuartileMethod
else:
    init_hashtable_with_values = _lazy_import(globals(), 'init_hashtable_with_values', 'aspose.words_foss.rw.dml.dmlenumutil', 'init_hashtable_with_values')
    AxisPosition = _lazy_import(globals(), 'AxisPosition', 'aspose.words_foss.model.drawing.charts.core.simpletypes.axisposition', 'AxisPosition')
    BarDirection = _lazy_import(globals(), 'BarDirection', 'aspose.words_foss.model.drawing.charts.core.simpletypes.bardirection', 'BarDirection')
    Grouping = _lazy_import(globals(), 'Grouping', 'aspose.words_foss.model.drawing.charts.core.simpletypes.grouping', 'Grouping')
    CrossBetween = _lazy_import(globals(), 'CrossBetween', 'aspose.words_foss.model.drawing.charts.core.simpletypes.crossbetween', 'CrossBetween')
    AxisCrosses = _lazy_import(globals(), 'AxisCrosses', 'aspose.words_foss.model.drawing.charts.axiscrosses', 'AxisCrosses')
    DisplayBlanksAs = _lazy_import(globals(), 'DisplayBlanksAs', 'aspose.words_foss.model.drawing.charts.core.simpletypes.displayblanksas', 'DisplayBlanksAs')
    ErrorBarDirection = _lazy_import(globals(), 'ErrorBarDirection', 'aspose.words_foss.model.drawing.charts.core.simpletypes.errorbardirection', 'ErrorBarDirection')
    ErrorBarType = _lazy_import(globals(), 'ErrorBarType', 'aspose.words_foss.model.drawing.charts.core.simpletypes.errorbartype', 'ErrorBarType')
    LabelAlignment = _lazy_import(globals(), 'LabelAlignment', 'aspose.words_foss.model.drawing.charts.core.simpletypes.labelalignment', 'LabelAlignment')
    LayoutMode = _lazy_import(globals(), 'LayoutMode', 'aspose.words_foss.model.drawing.charts.core.simpletypes.layoutmode', 'LayoutMode')
    LayoutTarget = _lazy_import(globals(), 'LayoutTarget', 'aspose.words_foss.model.drawing.charts.core.simpletypes.layouttarget', 'LayoutTarget')
    LegendPosition = _lazy_import(globals(), 'LegendPosition', 'aspose.words_foss.model.drawing.charts.legendposition', 'LegendPosition')
    MarkerSymbol = _lazy_import(globals(), 'MarkerSymbol', 'aspose.words_foss.model.drawing.charts.markersymbol', 'MarkerSymbol')
    OfPieType = _lazy_import(globals(), 'OfPieType', 'aspose.words_foss.model.drawing.charts.core.simpletypes.ofpietype', 'OfPieType')
    AxisOrientation = _lazy_import(globals(), 'AxisOrientation', 'aspose.words_foss.model.drawing.charts.axisorientation', 'AxisOrientation')
    PageSetupOrientation = _lazy_import(globals(), 'PageSetupOrientation', 'aspose.words_foss.model.drawing.charts.core.simpletypes.pagesetuporientation', 'PageSetupOrientation')
    PictureFormat = _lazy_import(globals(), 'PictureFormat', 'aspose.words_foss.model.drawing.charts.core.simpletypes.pictureformat', 'PictureFormat')
    RadarStyle = _lazy_import(globals(), 'RadarStyle', 'aspose.words_foss.model.drawing.charts.core.simpletypes.radarstyle', 'RadarStyle')
    SizeRepresents = _lazy_import(globals(), 'SizeRepresents', 'aspose.words_foss.model.drawing.charts.core.simpletypes.sizerepresents', 'SizeRepresents')
    SplitType = _lazy_import(globals(), 'SplitType', 'aspose.words_foss.model.drawing.charts.core.simpletypes.splittype', 'SplitType')
    AxisTickMark = _lazy_import(globals(), 'AxisTickMark', 'aspose.words_foss.model.drawing.charts.axistickmark', 'AxisTickMark')
    AxisTimeUnit = _lazy_import(globals(), 'AxisTimeUnit', 'aspose.words_foss.model.drawing.charts.axistimeunit', 'AxisTimeUnit')
    FormulaDirection = _lazy_import(globals(), 'FormulaDirection', 'aspose.words_foss.model.drawing.charts.core.simpletypes.formuladirection', 'FormulaDirection')
    SidePosition = _lazy_import(globals(), 'SidePosition', 'aspose.words_foss.model.drawing.charts.core.simpletypes.sideposition', 'SidePosition')
    PositionAlignment = _lazy_import(globals(), 'PositionAlignment', 'aspose.words_foss.model.drawing.charts.core.simpletypes.positionalignment', 'PositionAlignment')
    RegionLabelLayout = _lazy_import(globals(), 'RegionLabelLayout', 'aspose.words_foss.model.drawing.charts.core.simpletypes.regionlabellayout', 'RegionLabelLayout')
    ParentLabelLayout = _lazy_import(globals(), 'ParentLabelLayout', 'aspose.words_foss.model.drawing.charts.core.simpletypes.parentlabellayout', 'ParentLabelLayout')
    IntervalClosedSide = _lazy_import(globals(), 'IntervalClosedSide', 'aspose.words_foss.model.drawing.charts.core.simpletypes.intervalclosedside', 'IntervalClosedSide')
    QuartileMethod = _lazy_import(globals(), 'QuartileMethod', 'aspose.words_foss.model.drawing.charts.core.simpletypes.quartilemethod', 'QuartileMethod')

__axis_position_map: StringToIntBidirectionalMap = None
__bar_direction_map: StringToIntBidirectionalMap = None
__bar_grouping_map: StringToIntBidirectionalMap = None
__built_in_unit_map: StringToIntBidirectionalMap = None
__cross_between_map: StringToIntBidirectionalMap = None
__crosses_map: StringToIntBidirectionalMap = None
__data_label_position_map: StringToIntBidirectionalMap = None
__display_blanks_as_map: StringToIntBidirectionalMap = None
__error_bar_direction_map: StringToIntBidirectionalMap = None
__error_bar_type_map: StringToIntBidirectionalMap = None
__error_value_type_map: StringToIntBidirectionalMap = None
__label_alignment_map: StringToIntBidirectionalMap = None
__layout_mode_map: StringToIntBidirectionalMap = None
__layout_target_map: StringToIntBidirectionalMap = None
__legend_position_map: StringToIntBidirectionalMap = None
__marker_style_map: StringToIntBidirectionalMap = None
__of_pie_type_map: StringToIntBidirectionalMap = None
__orientation_map: StringToIntBidirectionalMap = None
__page_setup_orientation_map: StringToIntBidirectionalMap = None
__picture_format_map: StringToIntBidirectionalMap = None
__radar_style_map: StringToIntBidirectionalMap = None
__scatter_style: StringToIntBidirectionalMap = None
__shape_map: StringToIntBidirectionalMap = None
__size_represents_map: StringToIntBidirectionalMap = None
__split_type_map: StringToIntBidirectionalMap = None
__tick_label_position_map: StringToIntBidirectionalMap = None
__tick_mark_map: StringToIntBidirectionalMap = None
__time_unit_map: StringToIntBidirectionalMap = None
__trendline_type_map: StringToIntBidirectionalMap = None
__dimension_type_map: StringToIntBidirectionalMap = None
__formula_direction_map: StringToIntBidirectionalMap = None
__side_position_map: StringToIntBidirectionalMap = None
__position_alignment_map: StringToIntBidirectionalMap = None
__series_layout_map: StringToIntBidirectionalMap = None
__region_label_layout_map: StringToIntBidirectionalMap = None
__parent_label_layout_map: StringToIntBidirectionalMap = None
__interval_closed_side_map: StringToIntBidirectionalMap = None
__quartile_method_map: StringToIntBidirectionalMap = None


# The two marker conversions are written from the marker map: their C# is not among the members given.
def dml_to_marker_style(value: str) -> Any:
    return MarkerSymbol(__marker_style_map.get_value(value, MarkerSymbol.Default))


def marker_style_to_dml(value: Any) -> str:
    return __marker_style_map.get_value(int(value))


def _static_init() -> None:
    global __axis_position_map, __bar_direction_map, __bar_grouping_map, \
        __built_in_unit_map, __cross_between_map, __crosses_map, \
        __data_label_position_map, __display_blanks_as_map, \
        __error_bar_direction_map, __error_bar_type_map, \
        __error_value_type_map, __label_alignment_map, __layout_mode_map, \
        __layout_target_map, __legend_position_map, __marker_style_map, \
        __of_pie_type_map, __orientation_map, __page_setup_orientation_map, \
        __picture_format_map, __radar_style_map, __scatter_style, \
        __shape_map, __size_represents_map, __split_type_map, \
        __tick_label_position_map, __tick_mark_map, __time_unit_map, \
        __trendline_type_map, __dimension_type_map, __formula_direction_map, \
        __side_position_map, __position_alignment_map, __series_layout_map, \
        __region_label_layout_map, __parent_label_layout_map, \
        __interval_closed_side_map, __quartile_method_map

    __axis_position_map = init_hashtable_with_values(
        ["b", "l", "r", "t"],
        [int(AxisPosition.Bottom), int(AxisPosition.Left), int(AxisPosition.Right), int(AxisPosition.Top)])

    __bar_direction_map = init_hashtable_with_values(
        ["bar", "col"],
        [int(BarDirection.Bar), int(BarDirection.Column)])

    __bar_grouping_map = init_hashtable_with_values(
        ["clustered", "percentStacked", "stacked", "standard"],
        [int(Grouping.Clustered), int(Grouping.PercentStacked), int(Grouping.Stacked), int(Grouping.Standard)])

    __built_in_unit_map = init_hashtable_with_values(
        [
    'billions', 'hundredMillions', 'hundreds', 'hundredThousands', 'millions', 'tenMillions',
    'tenThousands', 'thousands', 'trillions', 'percentage',
],
        [2, 3, 4, 5, 6, 7, 8, 9, 10, 11])

    __cross_between_map = init_hashtable_with_values(
        ["between", "midCat"],
        [int(CrossBetween.Between), int(CrossBetween.MidpointOfCategory)])

    __crosses_map = init_hashtable_with_values(
        ["autoZero", "max", "min"],
        [int(AxisCrosses.Automatic), int(AxisCrosses.Maximum), int(AxisCrosses.Minimum)])

    __data_label_position_map = init_hashtable_with_values(
        ["b", "bestFit", "ctr", "inBase", "inEnd", "l", "outEnd", "r", "t"],
        [4, 8, 0, 5, 6, 1, 7, 2, 3])

    __display_blanks_as_map = init_hashtable_with_values(
        ["gap", "span", "zero"],
        [int(DisplayBlanksAs.Gap), int(DisplayBlanksAs.Span), int(DisplayBlanksAs.Zero)])

    __error_bar_direction_map = init_hashtable_with_values(
        ["x", "y"],
        [int(ErrorBarDirection.X), int(ErrorBarDirection.Y)])

    __error_bar_type_map = init_hashtable_with_values(
        ["both", "minus", "plus"],
        [int(ErrorBarType.Both), int(ErrorBarType.Minus), int(ErrorBarType.Plus)])

    __error_value_type_map = init_hashtable_with_values(
        ["cust", "fixedVal", "percentage", "stdDev", "stdErr"],
        [0, 1, 2, 3, 4])

    __label_alignment_map = init_hashtable_with_values(
        ["ctr", "l", "r"],
        [int(LabelAlignment.Center), int(LabelAlignment.Left), int(LabelAlignment.Right)])

    __layout_mode_map = init_hashtable_with_values(
        ["edge", "factor"],
        [int(LayoutMode.Edge), int(LayoutMode.Factor)])

    __layout_target_map = init_hashtable_with_values(
        ["inner", "outer"],
        [int(LayoutTarget.Inner), int(LayoutTarget.Outer)])

    __legend_position_map = init_hashtable_with_values(
        ["b", "l", "r", "t", "tr"],
        [int(LegendPosition.Bottom), int(LegendPosition.Left), int(LegendPosition.Right),
         int(LegendPosition.Top), int(LegendPosition.TopRight)])

    __marker_style_map = init_hashtable_with_values(
        ["circle", "dash", "diamond", "dot", "none", "picture",
         "plus", "square", "star", "triangle", "x"],
        [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11])

    __of_pie_type_map = init_hashtable_with_values(
        ["bar", "pie"],
        [int(OfPieType.Bar), int(OfPieType.Pie)])

    __orientation_map = init_hashtable_with_values(
        ["maxMin", "minMax"],
        [int(AxisOrientation.MaxMin), int(AxisOrientation.MinMax)])

    __page_setup_orientation_map = init_hashtable_with_values(
        ["default", "landscape", "portrait"],
        [int(PageSetupOrientation.Default), int(PageSetupOrientation.Landscape), int(PageSetupOrientation.Portrait)])

    __picture_format_map = init_hashtable_with_values(
        ["stack", "stackScale", "stretch"],
        [int(PictureFormat.Stack), int(PictureFormat.StackScale), int(PictureFormat.Stretch)])

    __radar_style_map = init_hashtable_with_values(
        ["filled", "marker", "standard"],
        [int(RadarStyle.Filled), int(RadarStyle.Marker), int(RadarStyle.Standard)])

    __scatter_style = init_hashtable_with_values(
        ["line", "lineMarker", "marker", "none", "smooth", "smoothMarker"],
        [0, 1, 2, 3, 4, 5])

    __shape_map = init_hashtable_with_values(
        ["box", "cone", "coneToMax", "cylinder", "pyramid", "pyramidToMax"],
        [0, 1, 2, 3, 4, 5])

    __size_represents_map = init_hashtable_with_values(
        ["area", "w"],
        [int(SizeRepresents.Area), int(SizeRepresents.Width)])

    __split_type_map = init_hashtable_with_values(
        ["auto", "cust", "percent", "pos", "val"],
        [int(SplitType.Auto), int(SplitType.Custom), int(SplitType.Percentage),
         int(SplitType.Position), int(SplitType.Value)])

    __tick_label_position_map = init_hashtable_with_values(
        ["high", "low", "nextTo", "none"],
        [0, 1, 2, 3])

    __tick_mark_map = init_hashtable_with_values(
        ["cross", "in", "none", "out"],
        [int(AxisTickMark.Cross), int(AxisTickMark.Inside), int(AxisTickMark.None_),
         int(AxisTickMark.Outside)])

    __time_unit_map = init_hashtable_with_values(
        ["days", "months", "years"],
        [int(AxisTimeUnit.Days), int(AxisTimeUnit.Months), int(AxisTimeUnit.Years)])

    __trendline_type_map = init_hashtable_with_values(
        ["exp", "linear", "log", "movingAvg", "poly", "power"],
        [0, 1, 2, 3, 4, 5])

    __dimension_type_map = init_hashtable_with_values(
        ["val", "x", "y", "size", "cat", "colorVal"],
        [0, 1, 2, 3, 4, 5])

    __formula_direction_map = init_hashtable_with_values(
        ["col", "row"],
        [int(FormulaDirection.Column), int(FormulaDirection.Row)])

    __side_position_map = init_hashtable_with_values(
        ["l", "t", "r", "b"],
        [int(SidePosition.Left), int(SidePosition.Top), int(SidePosition.Right),
         int(SidePosition.Bottom)])

    __position_alignment_map = init_hashtable_with_values(
        ["min", "ctr", "max"],
        [int(PositionAlignment.Minimum), int(PositionAlignment.Center),
         int(PositionAlignment.Maximum)])

    __series_layout_map = init_hashtable_with_values(
        ["boxWhisker", "clusteredColumn", "funnel", "paretoLine", "regionMap", "sunburst",
         "treemap", "waterfall"],
        [0, 1, 2, 3, 4, 5, 6, 7])

    __region_label_layout_map = init_hashtable_with_values(
        ["none", "bestFitOnly", "showAll"],
        [int(RegionLabelLayout.None_), int(RegionLabelLayout.BestFitOnly),
         int(RegionLabelLayout.ShowAll)])

    __parent_label_layout_map = init_hashtable_with_values(
        ["none", "banner", "overlapping"],
        [int(ParentLabelLayout.None_), int(ParentLabelLayout.Banner),
         int(ParentLabelLayout.Overlapping)])

    __interval_closed_side_map = init_hashtable_with_values(
        ["l", "r"],
        [int(IntervalClosedSide.Left), int(IntervalClosedSide.Right)])

    __quartile_method_map = init_hashtable_with_values(
        ["inclusive", "exclusive"],
        [int(QuartileMethod.InclusiveMedian), int(QuartileMethod.ExclusiveMedian)])


_static_init()