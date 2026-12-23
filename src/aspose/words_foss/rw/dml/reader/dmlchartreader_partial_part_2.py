from __future__ import annotations

from typing import overload

from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.rw.docx.reader.docxthemereader import DocxThemeReader
from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.rw.dml.reader.dmlchartaxisreader import DmlChartAxisReader
    from aspose.words_foss.rw.dml.reader.dmlchartcolorstylereader import DmlChartColorStyleReader
    from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader
    from aspose.words_foss.model.drawing.charts.core.dmlchartexchart import DmlChartExChart
    from aspose.words_foss.model.drawing.charts.core.dmlchartformat import DmlChartFormat
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartformatoverride import DmlChartFormatOverride
    from aspose.words_foss.model.drawing.charts.core.dmlchartplotarea import DmlChartPlotArea
    from aspose.words_foss.rw.dml.reader.dmlchartshapesreader import DmlChartShapesReader
    from aspose.words_foss.rw.dml.dmlchartsenum import dml_to_display_blanks_as
    from aspose.words_foss.model.drawing.charts.core.dmlchartspace import DmlChartSpace
    from aspose.words_foss.rw.dml.reader.dmlchartstylereader import DmlChartStyleReader
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    DmlChartAxisReader = _lazy_import(globals(), 'DmlChartAxisReader', 'aspose.words_foss.rw.dml.reader.dmlchartaxisreader', 'DmlChartAxisReader')
    DmlChartColorStyleReader = _lazy_import(globals(), 'DmlChartColorStyleReader', 'aspose.words_foss.rw.dml.reader.dmlchartcolorstylereader', 'DmlChartColorStyleReader')
    DmlChartComplexTypesReader = _lazy_import(globals(), 'DmlChartComplexTypesReader', 'aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader', 'DmlChartComplexTypesReader')
    DmlChartExChart = _lazy_import(globals(), 'DmlChartExChart', 'aspose.words_foss.model.drawing.charts.core.dmlchartexchart', 'DmlChartExChart')
    DmlChartFormat = _lazy_import(globals(), 'DmlChartFormat', 'aspose.words_foss.model.drawing.charts.core.dmlchartformat', 'DmlChartFormat')
    DmlChartPlotArea = _lazy_import(globals(), 'DmlChartPlotArea', 'aspose.words_foss.model.drawing.charts.core.dmlchartplotarea', 'DmlChartPlotArea')
    DmlChartShapesReader = _lazy_import(globals(), 'DmlChartShapesReader', 'aspose.words_foss.rw.dml.reader.dmlchartshapesreader', 'DmlChartShapesReader')
    dml_to_display_blanks_as = _lazy_import(globals(), 'dml_to_display_blanks_as', 'aspose.words_foss.rw.dml.dmlchartsenum', 'dml_to_display_blanks_as')
    DmlChartSpace = _lazy_import(globals(), 'DmlChartSpace', 'aspose.words_foss.model.drawing.charts.core.dmlchartspace', 'DmlChartSpace')
    DmlChartStyleReader = _lazy_import(globals(), 'DmlChartStyleReader', 'aspose.words_foss.rw.dml.reader.dmlchartstylereader', 'DmlChartStyleReader')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')


class DmlChartReader_partial_part_2:

    def build_chart_format(self) -> DmlChartFormat:
        document_reader = self._DmlChartReader__document_reader
        chart_format = DmlChartFormat()
        is_chart_ex = (
            self.xml_reader.namespace_uri
            == DocxNamespaces.get_namespace(DocxNamespace.DrawingMLChartEx, False)
        )

        while self.xml_reader.read_child("chart"):
            local_name = self.xml_reader.local_name
            if local_name == "autoTitleDeleted":
                chart_format.auto_title_deleted = self.xml_reader.read_bool_attribute(True)
            elif local_name == "backWall":
                chart_format.back_wall = DmlChartComplexTypesReader.read_chart_surface(document_reader)
            elif local_name == "dispBlanksAs":
                chart_format.disp_blanks_as = dml_to_display_blanks_as(self.xml_reader.read_attribute(""))
            elif local_name == "floor":
                chart_format.floor = DmlChartComplexTypesReader.read_chart_surface(document_reader)
            elif local_name == "legend":
                chart_format.legend = DmlChartComplexTypesReader.read_chart_legend(
                    document_reader, chart_format
                )
            elif local_name == "pivotFmts":
                chart_format.pivot_fmts = DmlChartComplexTypesReader.read_chart_pivot_formats(document_reader)
            elif local_name == "plotArea":
                chart_format.plot_area = self.build_plot_area(chart_format)
            elif local_name == "plotVisOnly":
                chart_format.plot_vis_only = self.xml_reader.read_bool_attribute(True)
            elif local_name == "showDLblsOverMax":
                chart_format.show_d_lbls_over_max = self.xml_reader.read_bool_attribute(True)
            elif local_name == "sideWall":
                chart_format.side_wall = DmlChartComplexTypesReader.read_chart_surface(document_reader)
            elif local_name == "title":
                chart_format.dc_title = DmlChartComplexTypesReader.read_chart_title(
                    chart_format, document_reader
                )
            elif local_name == "view3D":
                chart_format.view_3_d = DmlChartComplexTypesReader.read_chart_view_3_d(document_reader)
            elif local_name == "extLst":
                chart_format.extensions = DmlExtensionListReader.read(document_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)

        if is_chart_ex and chart_format.dc_title is None:
            chart_format.auto_title_deleted = True

        return chart_format

    @staticmethod
    def build_chart_space(reader: DocxDocumentReaderBase, chartSpace: DmlChartSpace) -> None:
        from aspose.words_foss.rw.dml.reader.dmlchartreader import DmlChartReader

        xml_reader = reader.xml_reader
        chart_reader = DmlChartReader(reader)

        while xml_reader.read_child("chartSpace"):
            local_name = xml_reader.local_name
            if local_name == "chart":
                chartSpace.chart_format = chart_reader.build_chart_format()
            elif local_name == "date1904":
                chartSpace.date_1904 = xml_reader.read_bool_attribute(False)
            elif local_name == "externalData":
                DmlChartReader.read_external_data(chartSpace, reader)
            elif local_name == "lang":
                chartSpace.lang = xml_reader.read_attribute("")
            elif local_name == "pivotSource":
                chartSpace.pivot_source = DmlChartComplexTypesReader.read_chart_pivot_source(reader)
            elif local_name == "protection":
                chartSpace.protection = DmlChartComplexTypesReader.read_chart_protection(xml_reader)
            elif local_name == "roundedCorners":
                chartSpace.rounded_corners = xml_reader.read_bool_attribute(True)
            elif local_name == "spPr":
                DmlChartComplexTypesReader.read_chart_sp_pr(reader, chartSpace.sp_pr)
            elif local_name == "style":
                chartSpace.style_index = xml_reader.read_int_attribute(0)
            elif local_name == "txPr":
                DmlChartComplexTypesReader.read_chart_tx_pr(reader, chartSpace.tx_pr)
            elif local_name == "userShapes":
                user_shapes_id = AnyXmlReader.read_attribute(xml_reader, "id", "")
                DmlChartShapesReader.read(reader, user_shapes_id)
            elif local_name == "AlternateContent":
                # WORDSNET-8006 Try to read style from fallback.
                # It seems MS Word 2013 always use AlternateContent to set style of the charts.
                chart_reader.try_read_fall_back_style(chartSpace)
            elif local_name == "clrMapOvr":
                chartSpace.color_map_override = DmlChartReader.read_color_map_override(reader)
            elif local_name == "extLst":
                chartSpace.extensions = DmlExtensionListReader.read(reader)
            elif local_name == "printSettings":
                DmlReaderBase.warn_not_supported_and_ignore_element(xml_reader)
            elif local_name == "chartData":
                # 2.24.3.10 CT_ChartData [MS-ODRAWXML]
                DmlChartReader.read_chart_data(chartSpace, reader)
            elif local_name == "fmtOvrs":
                # 2.24.3.27 CT_FormatOverrides [MS-ODRAWXML]
                DmlChartReader_partial_part_2.read_format_overrides(chartSpace.format_overrides, reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

    def build_plot_area(self, chartFormat: DmlChartFormat) -> DmlChartPlotArea:
        document_reader = self._DmlChartReader__document_reader
        plot_area = DmlChartPlotArea(chartFormat)
        if self.xml_reader.namespace_uri == DocxNamespaces.get_namespace(DocxNamespace.DrawingMLChartEx, False):
            chart = DmlChartExChart()
            # Need to assign a document: the defaults depend on the document version.
            chart.document = document_reader.document
            plot_area.add_chart(chart)

        while self.xml_reader.read_child("plotArea"):
            local_name = self.xml_reader.local_name
            if local_name in (
                "areaChart",
                "area3DChart",
                "lineChart",
                "line3DChart",
                "stockChart",
                "radarChart",
                "scatterChart",
                "pieChart",
                "pie3DChart",
                "doughnutChart",
                "barChart",
                "bar3DChart",
                "ofPieChart",
                "surfaceChart",
                "surface3DChart",
                "bubbleChart",
            ):
                plot_area.add_chart(self.build_chart(document_reader.document))
            elif local_name in ("valAx", "catAx", "dateAx", "serAx"):
                plot_area.add_axis(DmlChartAxisReader.read(document_reader, plot_area.first_chart, False))
            elif local_name == "layout":
                plot_area.layout = DmlChartComplexTypesReader.read_chart_layout(document_reader)
            elif local_name == "dTable":
                plot_area.data_table = DmlChartComplexTypesReader.read_chart_data_table(
                    document_reader, plot_area
                )
            elif local_name == "spPr":
                DmlChartComplexTypesReader.read_chart_sp_pr(document_reader, plot_area.sp_pr)
            elif local_name == "plotAreaRegion":
                # 2.24.3.65 CT_PlotAreaRegion [MS-ODRAWXML]
                self.read_plot_area_region(plot_area)
            elif local_name == "axis":
                # 2.24.3.3 CT_Axis [MS-ODRAWXML]
                plot_area.add_axis(DmlChartAxisReader.read(document_reader, plot_area.first_chart, True))
            elif local_name == "extLst":
                plot_area.extensions = DmlExtensionListReader.read(document_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)

        # WORDSNET-23232 Chart data for the axis may be null when an axis follows before a chart node in the markup.
        # Let's set first chart from the plot area collection as works the logic above.
        for axis in plot_area.axes:
            if axis.chart is None:
                axis.set_chart(plot_area.first_chart)

        plot_area.init_axis_direction()

        return plot_area

    @overload
    @staticmethod
    def read(reader: DocxDocumentReaderBase, /) -> Shape: ...
    @overload
    @staticmethod
    def read(reader: DocxDocumentReaderBase, chartSpace: DmlChartSpace, /) -> None: ...
    @staticmethod
    def read(reader: DocxDocumentReaderBase, chartSpace: DmlChartSpace = ..., /) -> Shape | None:
        if chartSpace is not ...:
            DmlChartReader_partial_part_2.build_chart_space(reader, chartSpace)
            return None

        xml_reader = reader.xml_reader

        if xml_reader.local_name != "chart":
            return None

        chart_id = None

        # Read id of the chart part and get it.
        while xml_reader.move_to_next_attribute():
            if xml_reader.local_name == "id":
                chart_id = xml_reader.value
            # Do nothing otherwise.

        if not stringutil.has_chars(chart_id):
            return None

        chart_space_reader = reader.switch_to_part_reader_by_rel_id(chart_id)

        chart_dml = Shape(reader.document, ShapeMarkupLanguage.Dml)
        reader.add_and_push_container(chart_dml)

        is_chart_ex = (
            chart_space_reader.namespace_uri
            == DocxNamespaces.get_namespace(DocxNamespace.DrawingMLChartEx, False)
        )
        chart_space = DmlChartSpace(is_chart_ex)
        chart_dml.dml_node = chart_space
        DmlChartReader_partial_part_2.build_chart_space(reader, chart_space)

        # Read theme override if exists.
        chart_space.theme_override = DocxThemeReader.read_theme_override(reader)

        is_iso_strict = reader.compliance_info.is_iso_strict

        if reader.switch_to_part_reader_by_rel_type(
            chart_space_reader.part,
            DocxNamespaces.get_namespace(DocxNamespace.DrawingMLChartColorStyle, is_iso_strict),
        ) is not None:
            chart_space.color_style = DmlChartColorStyleReader.read(reader)
            reader.restore_part_reader()
        if reader.switch_to_part_reader_by_rel_type(
            chart_space_reader.part,
            DocxNamespaces.get_namespace(DocxNamespace.DrawingMLChartStyle, is_iso_strict),
        ) is not None:
            chart_space.dml_chart_style = DmlChartStyleReader.read(reader)
            reader.restore_part_reader()

        reader.pop_container(NodeType.Shape)
        reader.restore_part_reader()

        return chart_dml

    @staticmethod
    def read_format_overrides(list: list[DmlChartFormatOverride], reader: DocxDocumentReaderBase) -> None:
        xml_reader = reader.xml_reader

        xml_reader.move_to_element()
        while xml_reader.read_child("fmtOvrs"):
            local_name = xml_reader.local_name
            if local_name == "fmtOvr":
                list.append(DmlChartComplexTypesReader.read_format_override(reader))
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)