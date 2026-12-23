from __future__ import annotations

import copy
from typing import overload

from aspose.words_foss.model.drawing.charts.core.ichartformatsource import IChartFormatSource
from aspose.words_foss.model.drawing.core.dml.idmlextensionlistsource import IDmlExtensionListSource
from aspose.words_foss.model.drawing.charts.legendposition import LegendPosition
from aspose.words_foss.model.drawing.charts.core.simpletypes.sideposition import SidePosition
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.chartcollectiondmlrunpropertiessource import ChartCollectionDmlRunPropertiesSource
    from aspose.words_foss.model.drawing.charts.chartformat import ChartFormat
    from aspose.words_foss.model.drawing.charts.chartshapetype import ChartShapeType
    from aspose.words_foss.model.drawing.charts.core.dmlchartformat import DmlChartFormat
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmanuallayout import DmlChartManualLayout
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr import DmlChartTxPr
    from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
    from aspose.words_foss.model.drawing.charts.core.simpletypes.positionalignment import PositionAlignment
else:
    ChartCollectionDmlRunPropertiesSource = _lazy_import(globals(), 'ChartCollectionDmlRunPropertiesSource', 'aspose.words_foss.model.drawing.charts.core.chartcollectiondmlrunpropertiessource', 'ChartCollectionDmlRunPropertiesSource')
    ChartFormat = _lazy_import(globals(), 'ChartFormat', 'aspose.words_foss.model.drawing.charts.chartformat', 'ChartFormat')
    ChartShapeType = _lazy_import(globals(), 'ChartShapeType', 'aspose.words_foss.model.drawing.charts.chartshapetype', 'ChartShapeType')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    DmlChartTxPr = _lazy_import(globals(), 'DmlChartTxPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr', 'DmlChartTxPr')
    DmlExtensionListSource = _lazy_import(globals(), 'DmlExtensionListSource', 'aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource', 'DmlExtensionListSource')
    Font = _lazy_import(globals(), 'Font', 'aspose.words_foss.model.text.font', 'Font')
    PositionAlignment = _lazy_import(globals(), 'PositionAlignment', 'aspose.words_foss.model.drawing.charts.core.simpletypes.positionalignment', 'PositionAlignment')


class ChartLegend(IDmlExtensionListSource, IChartFormatSource):
    DefaultPosition: LegendPosition = LegendPosition.Right
    ChartExDefaultSidePosition: SidePosition = SidePosition.Top

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, chartFormat: DmlChartFormat, /) -> None: ...
    def __init__(self, chartFormat: DmlChartFormat = ..., /) -> None:
        self.__extensions: 'StringToObjDictionary[DmlExtension]' = None
        self.__layout: DmlChartManualLayout = None
        self.__overlay: bool = False
        self.__sp_pr: DmlChartSpPr = None
        self.__tx_pr: DmlChartTxPr = None
        self.__legend_entries: 'ChartLegendEntryCollection' = None
        self.__is_visible: bool = False
        self.__side_position: SidePosition = SidePosition.Right
        self.__position_alignment: PositionAlignment = PositionAlignment.Center
        self.__font: Font = None
        self.__format: ChartFormat = None
        self.__chart_format: DmlChartFormat = None
        if chartFormat is not ...:
            from aspose.words_foss.model.drawing.charts.chartlegendentrycollection import ChartLegendEntryCollection

            self.__chart_format = chartFormat
            self.__legend_entries = ChartLegendEntryCollection(chartFormat)

    def add_entry(self, entry: 'ChartLegendEntry') -> None:
        self.__legend_entries.add_entry(entry)

    def clone(self, parentDmlChartFormat: DmlChartFormat) -> 'ChartLegend':
        lhs = copy.copy(self)
        lhs.__chart_format = parentDmlChartFormat

        if self.__layout is not None:
            lhs.__layout = self.__layout.clone()

        if self.__sp_pr is not None:
            lhs.__sp_pr = self.__sp_pr.clone()

        if self.__tx_pr is not None:
            lhs.__tx_pr = self.__tx_pr.clone()

        lhs.__legend_entries = self.__legend_entries.clone(parentDmlChartFormat)

        if self.__extensions is not None:
            lhs.__extensions = DmlExtensionListSource.clone_extensions(self.__extensions)

        lhs.__font = None

        return lhs

    @property
    def extensions(self) -> 'StringToObjDictionary[DmlExtension]':
        return self.__extensions

    @extensions.setter
    def extensions(self, value: 'StringToObjDictionary[DmlExtension]') -> None:
        self.__extensions = value

    @property
    def fill(self) -> DmlFill:
        return self.sp_pr.fill

    @fill.setter
    def fill(self, value: DmlFill) -> None:
        self.sp_pr.fill = value

    @property
    def font(self) -> Font:
        if self.__font is None:
            run_attr_source = ChartCollectionDmlRunPropertiesSource(
                self.tx_pr, self.__chart_format.dml_chart_space)
            self.__font = Font.make_font(run_attr_source, self.__chart_format.document)
        return self.__font

    @property
    def format(self) -> ChartFormat:
        if self.__format is None:
            self.__format = ChartFormat(self)
        return self.__format

    def get_entry(self, index: int) -> 'ChartLegendEntry':
        return self.__legend_entries.get_entry(index)

    @property
    def is_fill_supported(self) -> bool:
        return True

    @property
    def is_format_defined(self) -> bool:
        return not self.sp_pr.is_empty

    @property
    def is_visible(self) -> bool:
        return self.__is_visible

    @is_visible.setter
    def is_visible(self, value: bool) -> None:
        self.__is_visible = value

    @property
    def layout(self) -> DmlChartManualLayout:
        return self.__layout

    @layout.setter
    def layout(self, value: DmlChartManualLayout) -> None:
        self.__layout = value

    @property
    def legend_entries(self) -> 'ChartLegendEntryCollection':
        return self.__legend_entries

    def materialize_sp_pr(self) -> None:
        # Do nothing for a legend.
        pass

    @property
    def outline(self) -> DmlOutline:
        return self.sp_pr.outline

    @outline.setter
    def outline(self, value: DmlOutline) -> None:
        self.sp_pr.outline = value

    @property
    def overlay(self) -> bool:
        return self.__overlay

    @overlay.setter
    def overlay(self, value: bool) -> None:
        self.__overlay = value

    @property
    def position(self) -> LegendPosition:
        if not self.__is_visible:
            return LegendPosition.None_

        if self.__side_position == SidePosition.Left:
            return LegendPosition.Left
        if self.__side_position == SidePosition.Top:
            if self.__position_alignment == PositionAlignment.Maximum:
                return LegendPosition.TopRight
            return LegendPosition.Top
        if self.__side_position == SidePosition.Right:
            return LegendPosition.Right
        if self.__side_position == SidePosition.Bottom:
            return LegendPosition.Bottom
        return ChartLegend.DefaultPosition

    @position.setter
    def position(self, value: LegendPosition) -> None:
        if self.position == value:
            return

        old_is_visible = self.__is_visible

        self.set_position_internal(value)

        if not old_is_visible and self.__is_visible:
            self.__chart_format.dml_chart_space.apply_chart_style(self)

    @property
    def position_alignment(self) -> PositionAlignment:
        return self.__position_alignment

    @position_alignment.setter
    def position_alignment(self, value: PositionAlignment) -> None:
        self.__position_alignment = value

    def set_position_internal(self, value: LegendPosition) -> None:
        self.__is_visible = value != LegendPosition.None_

        if value == LegendPosition.TopRight:
            self.__position_alignment = PositionAlignment.Maximum
        else:
            self.__position_alignment = PositionAlignment.Center

        if value == LegendPosition.Bottom:
            self.__side_position = SidePosition.Bottom
        elif value == LegendPosition.Left:
            self.__side_position = SidePosition.Left
        elif value == LegendPosition.Right:
            self.__side_position = SidePosition.Right
        elif value in (LegendPosition.Top, LegendPosition.TopRight):
            self.__side_position = SidePosition.Top

    @property
    def shape_type(self) -> ChartShapeType:
        # Not supported by a legend.
        return ChartShapeType.Default

    @shape_type.setter
    def shape_type(self, value: ChartShapeType) -> None:
        # Not supported by a legend.
        pass

    @property
    def side_position(self) -> SidePosition:
        return self.__side_position

    @side_position.setter
    def side_position(self, value: SidePosition) -> None:
        self.__side_position = value

    @property
    def sp_pr(self) -> DmlChartSpPr:
        if self.__sp_pr is None:
            self.__sp_pr = DmlChartSpPr()
        return self.__sp_pr

    @property
    def theme_provider(self) -> IThemeProvider:
        return self.__chart_format.document.get_theme_internal()

    @property
    def tx_pr(self) -> DmlChartTxPr:
        if self.__tx_pr is None:
            self.__tx_pr = DmlChartTxPr()
        return self.__tx_pr


from inspect import getattr_static as _static

ChartLegend.__init__ = _api.keywords(_static(ChartLegend, '__init__'), False, [[], ['chartFormat']])
