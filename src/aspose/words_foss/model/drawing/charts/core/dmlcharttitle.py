from __future__ import annotations

from aspose.words_foss.model.drawing.charts.core.ichartformatsource import IChartFormatSource
from aspose.words_foss.model.drawing.charts.core.ichartitemtextproperties import IChartItemTextProperties
from aspose.words_foss.model.drawing.core.dml.idmlextensionlistsource import IDmlExtensionListSource
from aspose.words_foss.model.drawing.charts.core.dmlcharttitle_partial_part_1 import DmlChartTitle_partial_part_1
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartformat import ChartFormat
    from aspose.words_foss.model.drawing.charts.core.chartitemdmlrunpropertiessource import ChartItemDmlRunPropertiesSource
    from aspose.words_foss.model.drawing.charts.chartshapetype import ChartShapeType
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmanuallayout import DmlChartManualLayout
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttx import DmlChartTx
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr import DmlChartTxPr
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.drawing.charts.core.idmlcharttitleholder import IDmlChartTitleHolder
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
    from aspose.words_foss.model.drawing.charts.core.simpletypes.positionalignment import PositionAlignment
    from aspose.words_foss.model.drawing.charts.core.simpletypes.sideposition import SidePosition
else:
    ChartFormat = _lazy_import(globals(), 'ChartFormat', 'aspose.words_foss.model.drawing.charts.chartformat', 'ChartFormat')
    ChartItemDmlRunPropertiesSource = _lazy_import(globals(), 'ChartItemDmlRunPropertiesSource', 'aspose.words_foss.model.drawing.charts.core.chartitemdmlrunpropertiessource', 'ChartItemDmlRunPropertiesSource')
    ChartShapeType = _lazy_import(globals(), 'ChartShapeType', 'aspose.words_foss.model.drawing.charts.chartshapetype', 'ChartShapeType')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    Font = _lazy_import(globals(), 'Font', 'aspose.words_foss.model.text.font', 'Font')
    PositionAlignment = _lazy_import(globals(), 'PositionAlignment', 'aspose.words_foss.model.drawing.charts.core.simpletypes.positionalignment', 'PositionAlignment')
    SidePosition = _lazy_import(globals(), 'SidePosition', 'aspose.words_foss.model.drawing.charts.core.simpletypes.sideposition', 'SidePosition')


class DmlChartTitle(DmlChartTitle_partial_part_1, IDmlExtensionListSource, IChartItemTextProperties, IChartFormatSource):
    def __init__(self, chartTitleHolder: IDmlChartTitleHolder) -> None:
        self.__extensions: StringToObjDictionary[DmlExtension] = None
        self.__layout: DmlChartManualLayout = None
        self.__overlay: bool = False
        self.__sp_pr: DmlChartSpPr = None
        self.__tx: DmlChartTx = None
        self.__tx_pr: DmlChartTxPr = None
        self.__font: Font = None
        self.__font_run_properties_source: ChartItemDmlRunPropertiesSource = None
        self.__format: ChartFormat = None
        self.__title_holder: IDmlChartTitleHolder = chartTitleHolder
        self.__side_position: SidePosition = SidePosition.Top
        self.__position_alignment: PositionAlignment = PositionAlignment.Center

    @property
    def document(self) -> DocumentBase:
        return self.__title_holder.chart_space.dml.document

    @property
    def fill(self) -> DmlFill:
        return self.sp_pr.fill

    @fill.setter
    def fill(self, value: DmlFill) -> None:
        self.sp_pr.fill = value

    @property
    def font(self) -> Font:
        if self.__font is None:
            self.__font = Font(self.font_run_properties_source, self.document)
        return self.__font

    @property
    def font_run_properties_source(self) -> ChartItemDmlRunPropertiesSource:
        if self.__font_run_properties_source is None:
            self.__font_run_properties_source = ChartItemDmlRunPropertiesSource(self, self.__title_holder.chart_space)
        return self.__font_run_properties_source

    @property
    def format(self) -> ChartFormat:
        if self.__format is None:
            self.__format = ChartFormat(self)
        return self.__format

    @property
    def is_format_defined(self) -> bool:
        return not self.sp_pr.is_empty

    @property
    def item_sp_pr(self) -> DmlChartSpPr:
        return self.sp_pr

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
    def position_alignment(self) -> PositionAlignment:
        return self.__position_alignment

    @position_alignment.setter
    def position_alignment(self, value: PositionAlignment) -> None:
        self.__position_alignment = value

    def set_title_holder(self, value: IDmlChartTitleHolder) -> None:
        self.__title_holder = value

    @property
    def shape_type(self) -> ChartShapeType:
        # Not supported by a title.
        return ChartShapeType.Default

    @shape_type.setter
    def shape_type(self, value: ChartShapeType) -> None:
        # Not supported by a title.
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

    @sp_pr.setter
    def sp_pr(self, value: DmlChartSpPr) -> None:
        self.__sp_pr = value

    @property
    def theme_provider(self) -> IThemeProvider:
        return self.document.get_theme_internal()