from __future__ import annotations
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlluminancemodulation import DmlLuminanceModulation
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlluminanceoffset import DmlLuminanceOffset
from aspose.words_foss.model.drawing.core.dml.colors.dmlschemecolor import DmlSchemeColor
from aspose.words_foss.model.document.ichartinserter import IChartInserter
from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.drawing.shape import Shape
from aspose.words_foss.model.themes.themecolor import ThemeColor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.charts.charttype import ChartType
    from aspose.words_foss.model.drawing.charts.chartstyle import ChartStyle
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.dmlchartattrs import DmlChartAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartcolorstyle import DmlChartColorStyle
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartcolorstylevariation import DmlChartColorStyleVariation
    from aspose.words_foss.model.drawing.charts.core.dmlchartspace import DmlChartSpace
    from aspose.words_foss.model.drawing.charts.core.simpletypes.grouping import Grouping
    from aspose.words_foss.model.settings.mswordversion import MsWordVersion
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
    from aspose.words_foss.model.drawing.charts.core.simpletypes.ofpietype import OfPieType
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.drawing.sized import SizeD
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.drawing.wraptype import WrapType
    from aspose.words_foss.model.drawing import shapesizevalidationhelper
    from aspose.words_foss.model.document import warningstrings
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    ChartType = _lazy_import(globals(), 'ChartType', 'aspose.words_foss.model.drawing.charts.charttype', 'ChartType')
    ChartStyle = _lazy_import(globals(), 'ChartStyle', 'aspose.words_foss.model.drawing.charts.chartstyle', 'ChartStyle')
    DmlChartAttrs = _lazy_import(globals(), 'DmlChartAttrs', 'aspose.words_foss.model.drawing.charts.core.dmlchartattrs', 'DmlChartAttrs')
    DmlChartColorStyle = _lazy_import(globals(), 'DmlChartColorStyle', 'aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartcolorstyle', 'DmlChartColorStyle')
    DmlChartColorStyleVariation = _lazy_import(globals(), 'DmlChartColorStyleVariation', 'aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartcolorstylevariation', 'DmlChartColorStyleVariation')
    DmlChartSpace = _lazy_import(globals(), 'DmlChartSpace', 'aspose.words_foss.model.drawing.charts.core.dmlchartspace', 'DmlChartSpace')
    Grouping = _lazy_import(globals(), 'Grouping', 'aspose.words_foss.model.drawing.charts.core.simpletypes.grouping', 'Grouping')
    MsWordVersion = _lazy_import(globals(), 'MsWordVersion', 'aspose.words_foss.model.settings.mswordversion', 'MsWordVersion')
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')
    OfPieType = _lazy_import(globals(), 'OfPieType', 'aspose.words_foss.model.drawing.charts.core.simpletypes.ofpietype', 'OfPieType')
    OoxmlComplianceInfo = _lazy_import(globals(), 'OoxmlComplianceInfo', 'aspose.words_foss.model.document.ooxmlcomplianceinfo', 'OoxmlComplianceInfo')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    SizeD = _lazy_import(globals(), 'SizeD', 'aspose.words_foss.model.drawing.sized', 'SizeD')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    shapesizevalidationhelper = _lazy_import(globals(), 'shapesizevalidationhelper', 'aspose.words_foss.model.drawing', 'shapesizevalidationhelper')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')


class ChartInserter(IChartInserter):

    def create_chart_space(self, chartType: ChartType, document: Document) -> DmlChartSpace:
        is_chart_ex = self.is_chart_ex_chart(chartType)
        if is_chart_ex:
            if document.compliance_info is None:
                document.compliance_info = OoxmlComplianceInfo()

            document.compliance_info.mark_as_iso_transitional()

        chart_space = DmlChartSpace(is_chart_ex)
        self.read_preset_chart(chart_space, chartType, document.built_in_document_properties.version)

        chart = chart_space.first_chart
        self.set_chart_typed_properties(chartType, chart)

        return chart_space

    @staticmethod
    def generate_chart_color_style() -> DmlChartColorStyle:
        color_style = DmlChartColorStyle()
        color_style.id = "10"
        color_style.method = "cycle"

        color_style.colors = [
            DmlSchemeColor(ThemeColor.Accent1),
            DmlSchemeColor(ThemeColor.Accent2),
            DmlSchemeColor(ThemeColor.Accent3),
            DmlSchemeColor(ThemeColor.Accent4),
            DmlSchemeColor(ThemeColor.Accent5),
            DmlSchemeColor(ThemeColor.Accent6),
        ]

        color_style.variations = [
            DmlChartColorStyleVariation(),
            DmlChartColorStyleVariation(DmlLuminanceModulation(0.6)),
            DmlChartColorStyleVariation(DmlLuminanceModulation(0.8), DmlLuminanceOffset(0.2)),
            DmlChartColorStyleVariation(DmlLuminanceModulation(0.8)),
            DmlChartColorStyleVariation(DmlLuminanceModulation(0.6), DmlLuminanceOffset(0.4)),
            DmlChartColorStyleVariation(DmlLuminanceModulation(0.5)),
            DmlChartColorStyleVariation(DmlLuminanceModulation(0.7), DmlLuminanceOffset(0.3)),
            DmlChartColorStyleVariation(DmlLuminanceModulation(0.7)),
            DmlChartColorStyleVariation(DmlLuminanceModulation(0.5), DmlLuminanceOffset(0.5)),
        ]

        return color_style

    def insert_chart(self, chartType: ChartType, chartStyle: ChartStyle, horzPos: RelativeHorizontalPosition, left: float, vertPos: RelativeVerticalPosition, top: float, width: float, height: float, wrapType: WrapType, documentBuilder: DocumentBuilder) -> Shape:
        document = documentBuilder.document
        shape = Shape(document, ShapeMarkupLanguage.Dml)

        chart_space = self.create_chart_space(chartType, document)
        shape.dml_node = chart_space
        shape.run_pr = documentBuilder.get_run_pr_copy()
        shape.relative_horizontal_position = horzPos
        shape.left = left
        shape.relative_vertical_position = vertPos
        shape.top = top
        shape.wrap_type = wrapType

        compatibility = document.compatibility_options
        if (self.is_chart_ex_chart(chartType)
                or (chartStyle != ChartStyle.Normal)
                or (compatibility.msw_version >= MsWordVersionCore.Word2013)):
            chart_space.color_style = self.generate_chart_color_style()
            chart_space.set_chart_style(chartStyle, chartType, (chartStyle != ChartStyle.Normal))

            # WORDSNET-27030 It is needed to optimize the document to version 2013, otherwise MS Word will not allow
            # to insert Word 2016 charts into the document, even though such a chart is already present in it.
            if not compatibility.is_optimized and (compatibility.msw_version < MsWordVersionCore.Word2013):
                compatibility.optimize_for(MsWordVersion.Word2013)

                document.warn(
                    WarningType.MinorFormattingLoss,
                    WarningSource.Unknown,
                    warningstrings.OptimizedForWord2013)

        # WORDSNET-15923 If width or height is negative or zero chart has to be scaled to 100% of its container.
        # Preserve width/height ratio.
        if mathutil.is_less_or_equal(width, 0) or mathutil.is_less_or_equal(height, 0):
            container_size = shapesizevalidationhelper.get_container_size(shape, documentBuilder.current_paragraph)
            scaled_size = shapesizevalidationhelper.scale_to_fit_container(SizeD(0, 0), container_size, 0)

            width = scaled_size.width
            height = scaled_size.height

        shape.set_width_safe(width)
        shape.set_height_safe(height)

        # We presume we are inserting a top level shape, it has to be inserted into the tree
        # for the shape size validation below to work properly.
        documentBuilder.insert_node(shape)

        return shape

    @staticmethod
    def is_chart_ex_chart(chartType: ChartType) -> bool:
        if chartType in (
                ChartType.Treemap,
                ChartType.Sunburst,
                ChartType.Histogram,
                ChartType.Pareto,
                ChartType.BoxAndWhisker,
                ChartType.Waterfall,
                ChartType.Funnel):
            return True
        return False

    def read_preset_chart(self, chartSpace: DmlChartSpace, chartType: ChartType, documentVersion: int) -> None:
        from aspose.words_foss.rw.docx.reader import presetchartreader
        presetchartreader.read_preset_chart(chartSpace, chartType, documentVersion)

    @staticmethod
    def set_chart_typed_properties(chartType: ChartType, chart: DmlChart) -> None:
        chart_pr = chart.chart_pr
        if chartType == ChartType.AreaStacked:
            chart_pr.grouping = Grouping.Stacked
        elif chartType == ChartType.AreaPercentStacked:
            chart_pr.grouping = Grouping.PercentStacked
        elif chartType == ChartType.Area3DStacked:
            chart_pr.grouping = Grouping.Stacked
        elif chartType == ChartType.Area3DPercentStacked:
            chart_pr.grouping = Grouping.PercentStacked
        elif chartType == ChartType.BarStacked:
            chart_pr.grouping = Grouping.Stacked
            chart_pr.set_property(DmlChartAttrs.Overlap, 100)
        elif chartType == ChartType.BarPercentStacked:
            chart_pr.grouping = Grouping.PercentStacked
            chart_pr.set_property(DmlChartAttrs.Overlap, 100)
        elif chartType == ChartType.Bar3DStacked:
            chart_pr.grouping = Grouping.Stacked
        elif chartType == ChartType.Bar3DPercentStacked:
            chart_pr.grouping = Grouping.PercentStacked
        elif chartType == ChartType.Bubble3D:
            from aspose.words_foss.model.drawing.charts.core.dmlbubblechart import DmlBubbleChart
            bubble_chart: DmlBubbleChart = chart  # C#: ((DmlBubbleChart)chart).Bubble3D = true;
            bubble_chart.bubble_3_d = True
            for series in chart.series:
                series.bubble_3_d = True
        elif chartType == ChartType.ColumnStacked:
            chart_pr.grouping = Grouping.Stacked
            chart_pr.set_property(DmlChartAttrs.Overlap, 100)
        elif chartType == ChartType.ColumnPercentStacked:
            chart_pr.grouping = Grouping.PercentStacked
            chart_pr.set_property(DmlChartAttrs.Overlap, 100)
        elif chartType == ChartType.Column3DStacked:
            chart_pr.grouping = Grouping.Stacked
        elif chartType == ChartType.Column3DPercentStacked:
            chart_pr.grouping = Grouping.PercentStacked
        elif chartType == ChartType.LineStacked:
            chart_pr.grouping = Grouping.Stacked
        elif chartType == ChartType.LinePercentStacked:
            chart_pr.grouping = Grouping.PercentStacked
        elif chartType == ChartType.PieOfBar:
            chart_pr.of_pie_type = OfPieType.Bar
        elif chartType == ChartType.PieOfPie:
            chart_pr.of_pie_type = OfPieType.Pie
        # Every other chart type sets nothing beyond its preset.


ChartInserter._static_init = None