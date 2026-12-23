from __future__ import annotations
from typing import overload

from aspose.words_foss.model.drawing.core.dml.fills.dmlnofill import DmlNoFill
from aspose.words_foss.model.drawing.core.dml.fills.dmlsolidfill import DmlSolidFill
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chartaxis import ChartAxis
    from aspose.words_foss.model.drawing.charts.chartaxistype import ChartAxisType
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
    from aspose.words_foss.model.drawing.charts.core.dmlchartpr import DmlChartPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyleentry import DmlChartStyleEntry
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyleitem import DmlChartStyleItem
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr import DmlChartTxPr
    from aspose.words_foss.model.drawing.charts.core.dmlcharttype import DmlChartType
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype import DmlColorType
    from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype import DmlFillType
    from aspose.words_foss.model.drawing.core.dml.text.dmlfont import DmlFont
    from aspose.words_foss.model.drawing.core.dml.styles.dmlfontcollectionindex import DmlFontCollectionIndex
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraph import DmlParagraph
    from aspose.words_foss.model.drawing.core.dml.text.dmlrunproperties import DmlRunProperties
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.idmlcolormodifier import IDmlColorModifier
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
else:
    ChartAxisType = _lazy_import(globals(), 'ChartAxisType', 'aspose.words_foss.model.drawing.charts.chartaxistype', 'ChartAxisType')
    DmlChartStyleItem = _lazy_import(globals(), 'DmlChartStyleItem', 'aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyleitem', 'DmlChartStyleItem')
    DmlChartType = _lazy_import(globals(), 'DmlChartType', 'aspose.words_foss.model.drawing.charts.core.dmlcharttype', 'DmlChartType')
    DmlColorType = _lazy_import(globals(), 'DmlColorType', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype', 'DmlColorType')
    DmlExtensionListSource = _lazy_import(globals(), 'DmlExtensionListSource', 'aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource', 'DmlExtensionListSource')
    DmlFillType = _lazy_import(globals(), 'DmlFillType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype', 'DmlFillType')
    DmlFont = _lazy_import(globals(), 'DmlFont', 'aspose.words_foss.model.drawing.core.dml.text.dmlfont', 'DmlFont')
    DmlFontCollectionIndex = _lazy_import(globals(), 'DmlFontCollectionIndex', 'aspose.words_foss.model.drawing.core.dml.styles.dmlfontcollectionindex', 'DmlFontCollectionIndex')
    DmlOutline = _lazy_import(globals(), 'DmlOutline', 'aspose.words_foss.model.drawing.core.dml.outlines.dmloutline', 'DmlOutline')


class ChartStyleApplier_partial_part_3:
    @staticmethod
    def add_color_modifiers(color: DmlColor, colorModifiers: list[IDmlColorModifier]) -> DmlColor:
        color = color.clone()
        for colorModifier in colorModifiers:
            # It seems MS Word allows multiple modifiers of the same type and applies them all.
            color.color_modifiers.append(colorModifier.clone())
        return color

    def apply_style_color(self, fill: DmlFill, color: DmlColor, chartElementIndex: int) -> None:
        if fill is None or color is None:
            return

        color = self.resolve_style_color(color, chartElementIndex)

        if fill.dml_color_internal is not None and fill.dml_color_internal.color_type == DmlColorType.PlaceholderColor:
            fill.dml_color_internal = self.add_color_modifiers(color.clone(), fill.dml_color_internal.color_modifiers)

        if fill.dml_color_2_internal is not None and fill.dml_color_2_internal.color_type == DmlColorType.PlaceholderColor:
            fill.dml_color_2_internal = self.add_color_modifiers(color.clone(), fill.dml_color_2_internal.color_modifiers)

        if fill.dml_fill_type == DmlFillType.GradientFill:
            gradient_fill = fill
            for gradient_stop in gradient_fill.gradient_stops:
                if gradient_stop.color.color_type == DmlColorType.PlaceholderColor:
                    gradient_stop.color = self.add_color_modifiers(color.clone(), gradient_stop.color.color_modifiers)

    @overload
    def apply_style_entry(self, spPr: DmlChartSpPr, txPr: DmlChartTxPr, styleEntry: DmlChartStyleEntry, /) -> None: ...
    @overload
    def apply_style_entry(self, spPr: DmlChartSpPr, txPr: DmlChartTxPr, styleEntry: DmlChartStyleEntry, chartElementIndex: int, /) -> None: ...
    def apply_style_entry(self, spPr: DmlChartSpPr, txPr: DmlChartTxPr, styleEntry: DmlChartStyleEntry, chartElementIndex: int = ..., /) -> None:
        if chartElementIndex is ...:
            chartElementIndex = 0

        if self._ChartStyleApplier__chart_space.is_chart_ex:
            # Word 2016 chart automatically gets style from ChartStyle.
            if spPr is not None:
                spPr.clear()
            if txPr is not None:
                txPr.clear()
            return

        self.apply_style_entry_to_sp_pr(spPr, styleEntry, chartElementIndex)
        self.apply_style_entry_to_tx_pr(txPr, styleEntry, chartElementIndex)

    def apply_style_entry_to_sp_pr(self, spPr: DmlChartSpPr, styleEntry: DmlChartStyleEntry, chartElementIndex: int) -> None:
        if spPr is None:
            return

        # styleEntry.Modifiers are currently not supported.

        shape_pr = styleEntry.shape_pr

        if shape_pr is not None and shape_pr.fill is not None:
            spPr.fill = shape_pr.fill.clone()
        elif styleEntry.fill_reference.style_matrix_index > 0:
            spPr.fill = self.theme.get_fill_style(styleEntry.fill_reference.style_matrix_index - 1)
        else:
            spPr.fill = DmlNoFill()

        self.apply_style_color(spPr.fill, styleEntry.fill_reference.color, chartElementIndex)

        if shape_pr is not None and shape_pr.outline is not None:
            spPr.outline = shape_pr.outline.clone()
        elif styleEntry.line_reference.style_matrix_index > 0:
            spPr.outline = self.theme.get_line_style(styleEntry.line_reference.style_matrix_index - 1)
        else:
            spPr.outline = self.create_empty_dml_outline()

        if spPr.outline is not None and styleEntry.line_reference.color is not None:
            self.apply_style_color(spPr.outline.fill, styleEntry.line_reference.color, chartElementIndex)

        theme_effect_style = None
        if styleEntry.effect_reference.style_matrix_index > 0:
            theme_effect_style = self.theme.get_effect_style(styleEntry.effect_reference.style_matrix_index - 1)

        if shape_pr is not None and shape_pr.effects is not None:
            spPr.effects = shape_pr.effects.clone()
        elif theme_effect_style is not None:
            spPr.effects = theme_effect_style.effects.clone()
            spPr.effects.is_theme = False
        else:
            spPr.effects = None

        if spPr.effects is not None and styleEntry.effect_reference.color is not None:
            color = self.resolve_style_color(styleEntry.effect_reference.color, chartElementIndex)
            for effect in spPr.effects:
                effect.color = self.add_color_modifiers(color.clone(), effect.color.color_modifiers)

        if shape_pr is not None and shape_pr.scene_3_d_properties is not None:
            spPr.scene_3_d_prop = shape_pr.scene_3_d_properties.clone()
        elif theme_effect_style is not None:
            spPr.scene_3_d_prop = theme_effect_style.scene_3_d_properties
        else:
            spPr.scene_3_d_prop = None

        if shape_pr is not None and shape_pr.shape_3_d_properties is not None:
            spPr.shape_3_d_prop = shape_pr.shape_3_d_properties.clone()
        elif theme_effect_style is not None:
            spPr.shape_3_d_prop = theme_effect_style.shape_3_d_properties
        else:
            spPr.shape_3_d_prop = None

        if shape_pr is not None and shape_pr.sp_pr_extensions is not None:
            spPr.extensions = DmlExtensionListSource.clone_extensions(shape_pr.sp_pr_extensions)

    def apply_style_entry_to_tx_pr(self, txPr: DmlChartTxPr, styleEntry: DmlChartStyleEntry, chartElementIndex: int) -> None:
        if txPr is None:
            return

        txPr.body_pr = styleEntry.text_body_pr.clone() if styleEntry.text_body_pr is not None else None

        font_reference = styleEntry.font_reference
        font_index = font_reference.font_collection_index
        fill = None
        if font_reference.color is not None:
            fill = DmlSolidFill(self.resolve_style_color(font_reference.color, chartElementIndex))

        default_run_pr = styleEntry.default_run_pr
        if default_run_pr is not None:
            default_run_pr = default_run_pr.clone()
            self.set_fonts(default_run_pr, font_index)
            default_run_pr.fill = fill

            # It seems MS Word expands non-defined properties using defaults to not inherit from chart space or
            # from chart element specific defaults. Do the same.
            self.expand_properties(default_run_pr)

        self.set_paragraph_run_pr(txPr.first_paragraph, default_run_pr)

        for para in txPr.paragraphs:
            self.set_paragraph_run_pr(para, default_run_pr)

    @staticmethod
    def create_empty_dml_outline() -> DmlOutline:
        outline = DmlOutline()
        outline.fill = DmlNoFill()
        return outline

    @staticmethod
    def expand_properties(runPr: DmlRunProperties) -> None:
        from aspose.words_foss.model.drawing.charts.core.chartstyleapplier import ChartStyleApplier

        for property_ in ChartStyleApplier._ChartStyleApplier__expanded_run_properties:
            if not runPr.is_property_specified(property_):
                runPr.set_property(property_, runPr.get_property(property_))

    @staticmethod
    def get_axis_style_item(axis: ChartAxis) -> DmlChartStyleItem:
        axis_type = axis.type_
        if axis_type == ChartAxisType.Series:
            style_item = DmlChartStyleItem.SeriesAxis
        elif axis_type == ChartAxisType.Value:
            style_item = DmlChartStyleItem.ValueAxis
        else:
            # ChartAxisType.Category and every other value
            style_item = DmlChartStyleItem.CategoryAxis
        return style_item

    @staticmethod
    def get_chart_sp_pr(chartPr: DmlChartPr, visibilityAttr: DmlChartAttrs, spPrAttr: DmlChartAttrs) -> DmlChartSpPr:
        if bool(chartPr.get_property(visibilityAttr)):
            return chartPr.get_direct_property(spPrAttr)
        return None

    @staticmethod
    def get_data_point_style_item(chart: DmlChart) -> DmlChartStyleItem:
        # For information about which data point style items apply to which chart types, see 2.8.3.1
        # CT_ChartStyle [MS-ODRAWXML].

        if chart.chart_type == DmlChartType.SurfaceChart and chart.wireframe:
            return DmlChartStyleItem.DataPointWireframe

        if chart.is_3_d:
            return DmlChartStyleItem.DataPoint3D

        if chart.chart_type in (DmlChartType.LineChart, DmlChartType.RadarChart, DmlChartType.ScatterChart):
            return DmlChartStyleItem.DataPointLine

        return DmlChartStyleItem.DataPoint

    @staticmethod
    def need_preserve_data_point_no_line(chartType: DmlChartType) -> bool:
        # Data points on stock and scatter charts should not be connected by lines.
        if chartType == DmlChartType.ScatterChart or chartType == DmlChartType.StockChart:
            return True
        return False

    def resolve_style_color(self, color: DmlColor, chartElementIndex: int) -> DmlColor:
        if color.color_type != DmlColorType.ChartStyleColor:
            return color

        style_color = color
        color_index = chartElementIndex if style_color.is_auto else style_color.color_index
        return self._ChartStyleApplier__chart_space.color_style.get_color(color_index)

    @staticmethod
    def set_fonts(runPr: DmlRunProperties, themeFontIndex: DmlFontCollectionIndex) -> None:
        if themeFontIndex == DmlFontCollectionIndex.Major:
            runPr.latin_font = DmlFont("+mj-lt")
            runPr.east_asian_font = DmlFont("+mj-ea")
            runPr.complex_script_font = DmlFont("+mj-cs")
        elif themeFontIndex == DmlFontCollectionIndex.Minor:
            runPr.latin_font = DmlFont("+mn-lt")
            runPr.east_asian_font = DmlFont("+mn-ea")
            runPr.complex_script_font = DmlFont("+mn-cs")
        else:
            runPr.latin_font = None
            runPr.east_asian_font = None
            runPr.complex_script_font = None

    @staticmethod
    def set_paragraph_run_pr(para: DmlParagraph, runPr: DmlRunProperties) -> None:
        para.properties.default_run_properties = runPr.clone() if runPr is not None else None
        if runPr is not None and not runPr.is_empty:
            para.properties.has_default_run_properties = True

    @property
    def theme(self) -> IThemeProvider:
        if self._ChartStyleApplier__chart_space.theme_override is not None:
            return self._ChartStyleApplier__chart_space.theme_override

        # This initializes a theme if not defined yet.
        return self._ChartStyleApplier__chart_space.dml.document.theme