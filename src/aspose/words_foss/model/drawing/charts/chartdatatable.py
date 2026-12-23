from __future__ import annotations

import copy
from typing import TYPE_CHECKING

from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlluminancemodulation import DmlLuminanceModulation
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlluminanceoffset import DmlLuminanceOffset
from aspose.words_foss.model.drawing.core.dml.colors.dmlschemecolor import DmlSchemeColor
from aspose.words_foss.model.drawing.core.dml.fills.dmlsolidfill import DmlSolidFill
from aspose.words_foss.model.drawing.charts.core.ichartformatsource import IChartFormatSource
from aspose.words_foss.model.drawing.charts.core.ichartitemtextproperties import IChartItemTextProperties
from aspose.words_foss.model.themes.themecolor import ThemeColor
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartformat import ChartFormat
    from aspose.words_foss.model.drawing.charts.core.chartitemdmlrunpropertiessource import ChartItemDmlRunPropertiesSource
    from aspose.words_foss.model.drawing.charts.chartshapetype import ChartShapeType
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr import DmlChartTxPr
    from aspose.words_foss.model.drawing.core.dml.common.dmltextpoints import DmlTextPoints
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.text.font import Font
else:
    ChartFormat = _lazy_import(globals(), 'ChartFormat', 'aspose.words_foss.model.drawing.charts.chartformat', 'ChartFormat')
    ChartItemDmlRunPropertiesSource = _lazy_import(globals(), 'ChartItemDmlRunPropertiesSource', 'aspose.words_foss.model.drawing.charts.core.chartitemdmlrunpropertiessource', 'ChartItemDmlRunPropertiesSource')
    ChartShapeType = _lazy_import(globals(), 'ChartShapeType', 'aspose.words_foss.model.drawing.charts.chartshapetype', 'ChartShapeType')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    DmlChartTxPr = _lazy_import(globals(), 'DmlChartTxPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr', 'DmlChartTxPr')
    DmlTextPoints = _lazy_import(globals(), 'DmlTextPoints', 'aspose.words_foss.model.drawing.core.dml.common.dmltextpoints', 'DmlTextPoints')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    Font = _lazy_import(globals(), 'Font', 'aspose.words_foss.model.text.font', 'Font')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.dmlchartplotarea import DmlChartPlotArea
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttx import DmlChartTx
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider


class ChartDataTable(IChartItemTextProperties, IChartFormatSource):
    def __init__(self, plotArea: DmlChartPlotArea) -> None:
        self.__show: bool = False
        self.__has_legend_keys: bool = True
        self.__has_horizontal_border: bool = True
        self.__has_vertical_border: bool = True
        self.__has_outline_border: bool = True
        self.__sp_pr: DmlChartSpPr = None
        self.__tx_pr: DmlChartTxPr = None
        self.__font: Font = None
        self.__font_run_properties_source: ChartItemDmlRunPropertiesSource = None
        self.__format: ChartFormat = None
        self.__plot_area: DmlChartPlotArea = plotArea

    def clone(self) -> ChartDataTable:
        lhs = copy.copy(self)
        if self.__sp_pr is not None:
            lhs.__sp_pr = self.__sp_pr.clone()

        if self.__tx_pr is not None:
            lhs.__tx_pr = self.__tx_pr.clone()

        lhs.__font_run_properties_source = None
        lhs.__font = None
        lhs.__format = None

        return lhs

    @property
    def collection_tx_pr(self) -> DmlChartTxPr:
        return None

    @staticmethod
    def create_data_table_with_default_format(plotArea: DmlChartPlotArea) -> ChartDataTable:
        data_table = ChartDataTable(plotArea)

        # Define border line defaults.

        outline = data_table.sp_pr.outline
        outline.weight = 0.75

        border_color = DmlSchemeColor(ThemeColor.Text1)

        modulation = DmlLuminanceModulation()
        modulation.value = 0.15
        border_color.color_modifiers.append(modulation)

        offset = DmlLuminanceOffset()
        offset.value = 0.85
        border_color.color_modifiers.append(offset)

        outline.fill = DmlSolidFill(border_color)

        # Define font defaults.

        paragraph = data_table.tx_pr.add_paragraph()
        properties = paragraph.properties
        properties.has_default_run_properties = True
        properties.default_run_properties.font_size = DmlTextPoints(900)

        text_color = DmlSchemeColor(ThemeColor.Text1)

        modulation = DmlLuminanceModulation()
        modulation.value = 0.65
        text_color.color_modifiers.append(modulation)

        offset = DmlLuminanceOffset()
        offset.value = 0.35
        text_color.color_modifiers.append(offset)

        properties.default_run_properties.fill = DmlSolidFill(text_color)

        return data_table

    def fetch_special_default_run_property_value(self, key: int) -> object:
        return None  # Not used for data table.

    @property
    def fill(self) -> DmlFill:
        return self.sp_pr.fill

    @fill.setter
    def fill(self, value: DmlFill) -> None:
        self.sp_pr.fill = value

    @property
    def font(self) -> Font:
        if self.__font is None:
            self.__font = Font(self.font_run_properties_source, self.__plot_area.parent_chart_format.document)

        return self.__font

    @property
    def font_run_properties_source(self) -> ChartItemDmlRunPropertiesSource:
        if self.__font_run_properties_source is None:
            self.__font_run_properties_source = ChartItemDmlRunPropertiesSource(
                self, self.__plot_area.parent_chart_format.dml_chart_space)

        return self.__font_run_properties_source

    @property
    def format(self) -> ChartFormat:
        if self.__format is None:
            self.__format = ChartFormat(self)

        return self.__format

    def generate_item_text(self) -> str:
        return None  # Not used for data table.

    def get_relative_property_value(self, key: int, value: object) -> object:
        return value

    @property
    def has_horizontal_border(self) -> bool:
        return self.__has_horizontal_border

    @has_horizontal_border.setter
    def has_horizontal_border(self, value: bool) -> None:
        self.__has_horizontal_border = value

    @property
    def has_legend_keys(self) -> bool:
        return self.__has_legend_keys

    @has_legend_keys.setter
    def has_legend_keys(self, value: bool) -> None:
        self.__has_legend_keys = value

    @property
    def has_outline_border(self) -> bool:
        return self.__has_outline_border

    @has_outline_border.setter
    def has_outline_border(self, value: bool) -> None:
        self.__has_outline_border = value

    @property
    def has_vertical_border(self) -> bool:
        return self.__has_vertical_border

    @has_vertical_border.setter
    def has_vertical_border(self, value: bool) -> None:
        self.__has_vertical_border = value

    def is_data_table_supported(self) -> bool:
        for chart in self.__plot_area.charts:
            if (chart.is_scatter or
                    chart.is_pie_chart or
                    chart.is_surface_chart or
                    chart.is_surface_3_d_chart or
                    chart.is_radar_chart or
                    chart.is_chart_ex):
                return False

        return True

    @property
    def is_fill_supported(self) -> bool:
        return True

    @property
    def is_format_defined(self) -> bool:
        return not self.sp_pr.is_empty

    @property
    def item_sp_pr(self) -> DmlChartSpPr:
        return self.sp_pr

    @property
    def item_tx(self) -> DmlChartTx:
        return None

    @property
    def item_tx_pr(self) -> DmlChartTxPr:
        return self.tx_pr

    @item_tx_pr.setter
    def item_tx_pr(self, value: DmlChartTxPr) -> None:
        self.__tx_pr = value

    def materialize_sp_pr(self) -> None:
        # Do nothing for a data table.
        pass

    @property
    def outline(self) -> DmlOutline:
        return self.sp_pr.outline

    @outline.setter
    def outline(self, value: DmlOutline) -> None:
        self.sp_pr.outline = value

    def set_plot_area(self, plotArea: DmlChartPlotArea) -> None:
        self.__plot_area = plotArea

    def set_show_internal(self, value: bool) -> None:
        self.__show = value

    @property
    def shape_type(self) -> ChartShapeType:
        # Not supported by axis.
        return ChartShapeType.Default

    @shape_type.setter
    def shape_type(self, value: ChartShapeType) -> None:
        # Not supported by axis.
        pass

    @property
    def show(self) -> bool:
        return self.__show

    @show.setter
    def show(self, value: bool) -> None:
        if self.__show == value:
            return

        if value and not self.is_data_table_supported():
            raise InvalidOperationException("This chart type does not support a data table.")

        self.__show = value
        if self.__show:
            self.__plot_area.parent_chart_format.dml_chart_space.apply_chart_style(self)

    @property
    def sp_pr(self) -> DmlChartSpPr:
        if self.__sp_pr is None:
            self.__sp_pr = DmlChartSpPr()

        return self.__sp_pr

    @property
    def theme_provider(self) -> IThemeProvider:
        return self.__plot_area.parent_chart_format.document.get_theme_internal()

    @property
    def tx_pr(self) -> DmlChartTxPr:
        if self.__tx_pr is None:
            self.__tx_pr = DmlChartTxPr()

        return self.__tx_pr

    def set_plot_area_placeholder_guard(self) -> None:
        pass


from inspect import getattr_static as _static

ChartDataTable.__init__ = _api.keywords(_static(ChartDataTable, '__init__'), False, [['plotArea']])
