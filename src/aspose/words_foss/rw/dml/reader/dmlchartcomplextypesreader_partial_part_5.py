from __future__ import annotations
from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.intlist import IntList
    from aspose.words_foss.model.drawing.charts.chartdatatable import ChartDataTable
    from aspose.words_foss.model.drawing.charts.chartlegend import ChartLegend
    from aspose.words_foss.model.drawing.charts.chartlegendentry import ChartLegendEntry
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartbandformats import DmlChartBandFormats
    from aspose.words_foss.model.drawing.charts.core.dmlchartformat import DmlChartFormat
    from aspose.words_foss.model.drawing.charts.core.dmlchartplotarea import DmlChartPlotArea
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartpivotformat import DmlChartPivotFormat
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartpivotformats import DmlChartPivotFormats
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartpivotsource import DmlChartPivotSource
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartprotection import DmlChartProtection
    from aspose.words_foss.rw.dml.dmlchartsenum import dml_to_legend_position
    from aspose.words_foss.rw.dml.dmlchartsenum import dml_to_position_alignment
    from aspose.words_foss.rw.dml.dmlchartsenum import dml_to_side_position
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsurface import DmlChartSurface
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartupdownbars import DmlChartUpDownBars
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartview3d import DmlChartView3D
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
else:
    IntList = _lazy_import(globals(), 'IntList', 'aspose.foundation.collections.auto.intlist', 'IntList')
    ChartDataTable = _lazy_import(globals(), 'ChartDataTable', 'aspose.words_foss.model.drawing.charts.chartdatatable', 'ChartDataTable')
    ChartLegend = _lazy_import(globals(), 'ChartLegend', 'aspose.words_foss.model.drawing.charts.chartlegend', 'ChartLegend')
    ChartLegendEntry = _lazy_import(globals(), 'ChartLegendEntry', 'aspose.words_foss.model.drawing.charts.chartlegendentry', 'ChartLegendEntry')
    DmlChartPivotFormat = _lazy_import(globals(), 'DmlChartPivotFormat', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartpivotformat', 'DmlChartPivotFormat')
    DmlChartPivotFormats = _lazy_import(globals(), 'DmlChartPivotFormats', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartpivotformats', 'DmlChartPivotFormats')
    DmlChartPivotSource = _lazy_import(globals(), 'DmlChartPivotSource', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartpivotsource', 'DmlChartPivotSource')
    DmlChartProtection = _lazy_import(globals(), 'DmlChartProtection', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartprotection', 'DmlChartProtection')
    dml_to_legend_position = _lazy_import(globals(), 'dml_to_legend_position', 'aspose.words_foss.rw.dml.dmlchartsenum', 'dml_to_legend_position')
    dml_to_position_alignment = _lazy_import(globals(), 'dml_to_position_alignment', 'aspose.words_foss.rw.dml.dmlchartsenum', 'dml_to_position_alignment')
    dml_to_side_position = _lazy_import(globals(), 'dml_to_side_position', 'aspose.words_foss.rw.dml.dmlchartsenum', 'dml_to_side_position')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    DmlChartSurface = _lazy_import(globals(), 'DmlChartSurface', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsurface', 'DmlChartSurface')
    DmlChartView3D = _lazy_import(globals(), 'DmlChartView3D', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartview3d', 'DmlChartView3D')


class DmlChartComplexTypesReader_partial_part_5:
    @staticmethod
    def read_chart_band_fmt(reader: DocxDocumentReaderBase, bandFmts: DmlChartBandFormats) -> None:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        xml_reader = reader.xml_reader

        index = 0
        sp_pr = DmlChartSpPr()

        while xml_reader.read_child("bandFmt"):
            name = xml_reader.local_name
            if name == "idx":
                index = xml_reader.read_int_attribute(0)
            elif name == "spPr":
                DmlChartComplexTypesReader.read_chart_sp_pr(reader, sp_pr)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        bandFmts.add_fmt(index, sp_pr)

    @staticmethod
    def read_chart_band_fmts(reader: DocxDocumentReaderBase, bandFmts: DmlChartBandFormats) -> None:
        xml_reader = reader.xml_reader

        while xml_reader.read_child("bandFmts"):
            name = xml_reader.local_name
            if name == "bandFmt":
                DmlChartComplexTypesReader_partial_part_5.read_chart_band_fmt(reader, bandFmts)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

    @staticmethod
    def read_chart_custom_split(reader: NrxXmlReader) -> list[int]:
        splits_list = IntList.create_allocated()

        while reader.read_child("custSplit"):
            name = reader.local_name
            if name == "secondPiePt":
                splits_list.add(reader.read_int_attribute(0))
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(reader)

        return splits_list.to_array()

    @staticmethod
    def read_chart_data_table(reader: DocxDocumentReaderBase, plotArea: DmlChartPlotArea) -> ChartDataTable:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        xml_reader = reader.xml_reader

        dt = ChartDataTable(plotArea)
        # If a data table element is present, the data table is shown.
        dt.set_show_internal(True)

        while xml_reader.read_child("dTable"):
            name = xml_reader.local_name
            if name == "showHorzBorder":
                dt.has_horizontal_border = xml_reader.read_bool_attribute(True)
            elif name == "showKeys":
                dt.has_legend_keys = xml_reader.read_bool_attribute(True)
            elif name == "showOutline":
                dt.has_outline_border = xml_reader.read_bool_attribute(True)
            elif name == "showVertBorder":
                dt.has_vertical_border = xml_reader.read_bool_attribute(True)
            elif name == "spPr":
                DmlChartComplexTypesReader.read_chart_sp_pr(reader, dt.sp_pr)
            elif name == "txPr":
                DmlChartComplexTypesReader.read_chart_tx_pr(reader, dt.tx_pr)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        return dt

    @staticmethod
    def read_chart_legend(reader: DocxDocumentReaderBase, chartFormat: DmlChartFormat) -> ChartLegend:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        xml_reader = reader.xml_reader
        legend = ChartLegend(chartFormat)
        legend.is_visible = True
        if xml_reader.namespace_uri == DocxNamespaces.get_namespace(DocxNamespace.DrawingMLChartEx, False):
            # Default position is different in Word 2016 charts.
            legend.side_position = ChartLegend.ChartExDefaultSidePosition

        # Read attributes of the 2.24.3.54 CT_Legend complex type [MS-ODRAWXML].
        while xml_reader.move_to_next_attribute():
            name = xml_reader.local_name
            if name == "pos":
                legend.side_position = dml_to_side_position(
                    xml_reader.value, ChartLegend.ChartExDefaultSidePosition)
            elif name == "align":
                legend.position_alignment = dml_to_position_alignment(xml_reader.value)
            elif name == "overlay":
                legend.overlay = xml_reader.value_as_bool
            else:
                DmlReaderBase.warn_unexpected(xml_reader)

        xml_reader.move_to_element()
        while xml_reader.read_child("legend"):
            name = xml_reader.local_name
            if name == "layout":
                legend.layout = DmlChartComplexTypesReader.read_chart_layout(reader)
            elif name == "legendEntry":
                legend.add_entry(DmlChartComplexTypesReader_partial_part_5.read_chart_legend_entry(reader))
            elif name == "legendPos":
                legend.set_position_internal(dml_to_legend_position(xml_reader.read_attribute("")))
            elif name == "overlay":
                legend.overlay = xml_reader.read_bool_attribute(True)
            elif name == "spPr":
                DmlChartComplexTypesReader.read_chart_sp_pr(reader, legend.sp_pr)
            elif name == "txPr":
                DmlChartComplexTypesReader.read_chart_tx_pr(reader, legend.tx_pr)
            elif name == "extLst":
                legend.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        return legend

    @staticmethod
    def read_chart_legend_entry(reader: DocxDocumentReaderBase) -> ChartLegendEntry:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        entry = ChartLegendEntry()
        xml_reader = reader.xml_reader

        while xml_reader.read_child("legendEntry"):
            name = xml_reader.local_name
            if name == "delete":
                entry.is_hidden = xml_reader.read_bool_attribute(True)
            elif name == "idx":
                entry.index = xml_reader.read_int_attribute(0)
            elif name == "txPr":
                DmlChartComplexTypesReader.read_chart_tx_pr(reader, entry.tx_pr)
            elif name == "extLst":
                entry.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        return entry

    @staticmethod
    def read_chart_pivot_format(reader: DocxDocumentReaderBase) -> DmlChartPivotFormat:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        pivot_format = DmlChartPivotFormat(reader.document.get_theme_internal())
        xml_reader = reader.xml_reader

        while xml_reader.read_child("pivotFmt"):
            name = xml_reader.local_name
            if name == "dLbl":
                pivot_format.d_lbl = DmlChartComplexTypesReader.read_chart_data_label(reader, None, None)
            elif name == "idx":
                pivot_format.index = xml_reader.read_int_attribute(0)
            elif name == "marker":
                DmlChartComplexTypesReader.read_chart_marker(reader, pivot_format.marker)
            elif name == "spPr":
                DmlChartComplexTypesReader.read_chart_sp_pr(reader, pivot_format.sp_pr)
            elif name == "txPr":
                DmlChartComplexTypesReader.read_chart_tx_pr(reader, pivot_format.tx_pr)
            elif name == "extLst":
                pivot_format.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        return pivot_format

    @staticmethod
    def read_chart_pivot_formats(reader: DocxDocumentReaderBase) -> DmlChartPivotFormats:
        pivot_formats = DmlChartPivotFormats()

        while reader.xml_reader.read_child("pivotFmts"):
            name = reader.xml_reader.local_name
            if name == "pivotFmt":
                pivot_formats.add_fmt(DmlChartComplexTypesReader_partial_part_5.read_chart_pivot_format(reader))
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(reader.xml_reader)

        return pivot_formats

    @staticmethod
    def read_chart_pivot_source(reader: DocxDocumentReaderBase) -> DmlChartPivotSource:
        xml_reader = reader.xml_reader

        pivot_source = DmlChartPivotSource()

        while xml_reader.read_child("pivotSource"):
            name = xml_reader.local_name
            if name == "fmtId":
                pivot_source.fmt_id = xml_reader.read_int_attribute(0)
            elif name == "name":
                pivot_source.name = xml_reader.read_string()
            elif name == "extLst":
                pivot_source.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        return pivot_source

    @staticmethod
    def read_chart_protection(reader: NrxXmlReader) -> DmlChartProtection:
        protection = DmlChartProtection()

        while reader.read_child("protection"):
            name = reader.local_name
            if name == "chartObject":
                protection.chart_object = reader.read_bool_attribute(True)
            elif name == "data":
                protection.data = reader.read_bool_attribute(True)
            elif name == "formatting":
                protection.formatting = reader.read_bool_attribute(True)
            elif name == "selection":
                protection.selection = reader.read_bool_attribute(True)
            elif name == "userInterface":
                protection.user_interface = reader.read_bool_attribute(True)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(reader)

        return protection

    @staticmethod
    def read_chart_surface(reader: DocxDocumentReaderBase) -> DmlChartSurface:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        xml_reader = reader.xml_reader

        tag_name = xml_reader.local_name
        surface = DmlChartSurface()

        while xml_reader.read_child(tag_name):
            name = xml_reader.local_name
            if name == "thickness":
                surface.thickness = xml_reader.read_int_attribute(0)
            elif name == "pictureOptions":
                surface.picture_options = DmlChartComplexTypesReader.read_chart_picture_options(xml_reader)
            elif name == "spPr":
                DmlChartComplexTypesReader.read_chart_sp_pr(reader, surface.sp_pr)
            elif name == "extLst":
                surface.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        return surface

    @staticmethod
    def read_chart_up_down_bars(reader: DocxDocumentReaderBase, upDownBars: DmlChartUpDownBars) -> None:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        upDownBars.is_visible = True
        xml_reader = reader.xml_reader

        while xml_reader.read_child("upDownBars"):
            name = xml_reader.local_name
            if name == "downBars":
                upDownBars.has_down_bars = True
                DmlChartComplexTypesReader.read_chart_sp_pr_container(reader, upDownBars.down_bars)
            elif name == "gapWidth":
                upDownBars.gap_width = xml_reader.read_int_attribute(150)
            elif name == "upBars":
                upDownBars.has_up_bars = True
                DmlChartComplexTypesReader.read_chart_sp_pr_container(reader, upDownBars.up_bars)
            elif name == "extLst":
                upDownBars.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

    @staticmethod
    def read_chart_view_3_d(reader: DocxDocumentReaderBase) -> DmlChartView3D:
        xml_reader = reader.xml_reader

        view_3d = DmlChartView3D()

        while xml_reader.read_child("view3D"):
            name = xml_reader.local_name
            if name == "depthPercent":
                view_3d.depth_percent = xml_reader.read_int_attribute(100)
            elif name == "hPercent":
                view_3d.h_percent = xml_reader.read_int_attribute(100)
            elif name == "perspective":
                view_3d.perspective = xml_reader.read_int_attribute(30)
            elif name == "rAngAx":
                view_3d.r_ang_ax = xml_reader.read_bool_attribute(True)
            elif name == "rotX":
                view_3d.rot_x = xml_reader.read_int_attribute(0)
            elif name == "rotY":
                view_3d.rot_y = xml_reader.read_int_attribute(0)
            elif name == "extLst":
                view_3d.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        return view_3d