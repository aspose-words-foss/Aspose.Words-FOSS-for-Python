from __future__ import annotations
from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.xml import xmlutilpal
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from aspose.words_foss.model.drawing.charts.chartdatalabel import ChartDataLabel
    from aspose.words_foss.model.drawing.charts.chartdatalabelcollection import ChartDataLabelCollection
    from aspose.words_foss.model.drawing.charts.chartseries import ChartSeries
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.drawing.charts.core.dmlchart import DmlChart
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs import DmlChartDataLabelAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelpr import DmlChartDataLabelPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatasource import DmlChartDataSource
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharterrorbars import DmlChartErrorBars
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartshapeproperties import DmlChartShapeProperties
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr import DmlChartTxPr
    from aspose.words_foss.rw.dml import dmlchartsenum
    from aspose.words_foss.rw.dml.reader.dmlnodepropertiesreader import DmlNodePropertiesReader
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    xmlutilpal = _lazy_import(globals(), 'xmlutilpal', 'aspose.foundation.xml', 'xmlutilpal')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    ChartDataLabel = _lazy_import(globals(), 'ChartDataLabel', 'aspose.words_foss.model.drawing.charts.chartdatalabel', 'ChartDataLabel')
    ChartDataLabelCollection = _lazy_import(globals(), 'ChartDataLabelCollection', 'aspose.words_foss.model.drawing.charts.chartdatalabelcollection', 'ChartDataLabelCollection')
    DmlChartDataLabelAttrs = _lazy_import(globals(), 'DmlChartDataLabelAttrs', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs', 'DmlChartDataLabelAttrs')
    DmlChartDataLabelPr = _lazy_import(globals(), 'DmlChartDataLabelPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelpr', 'DmlChartDataLabelPr')
    DmlChartErrorBars = _lazy_import(globals(), 'DmlChartErrorBars', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharterrorbars', 'DmlChartErrorBars')
    DmlChartShapeProperties = _lazy_import(globals(), 'DmlChartShapeProperties', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartshapeproperties', 'DmlChartShapeProperties')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    DmlChartTxPr = _lazy_import(globals(), 'DmlChartTxPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr', 'DmlChartTxPr')
    dmlchartsenum = _lazy_import(globals(), 'dmlchartsenum', 'aspose.words_foss.rw.dml', 'dmlchartsenum')
    DmlNodePropertiesReader = _lazy_import(globals(), 'DmlNodePropertiesReader', 'aspose.words_foss.rw.dml.reader.dmlnodepropertiesreader', 'DmlNodePropertiesReader')


class DmlChartComplexTypesReader_partial_part_3:
    @staticmethod
    def read_chart_data_label(reader: DocxDocumentReaderBase, parentLabelPr: DmlChartDataLabelPr, series: ChartSeries) -> ChartDataLabel:
        xml_reader = reader.xml_reader
        label = ChartDataLabel(parentLabelPr, series)
        tag_name = xml_reader.local_name

        if xml_reader.namespace_uri == DocxNamespaces.get_namespace(DocxNamespace.DrawingMLChartEx, False):
            while xml_reader.move_to_next_attribute():
                name = xml_reader.local_name
                if name == "idx":
                    label.index = xml_reader.value_as_int
                elif name == "pos":
                    label.label_pr.set_property(DmlChartDataLabelAttrs.DLblPos, dmlchartsenum.dml_to_data_label_position(xml_reader.value))
                else:
                    DmlReaderBase.warn_unexpected(xml_reader)

            xml_reader.move_to_element()

        while xml_reader.read_child(tag_name):
            DmlChartComplexTypesReader_partial_part_3.read_chart_data_label_option(reader, label.label_pr, False)

        return label

    @staticmethod
    def read_chart_data_label_collection(reader: DocxDocumentReaderBase, chart: DmlChart, series: ChartSeries) -> ChartDataLabelCollection:
        xml_reader = reader.xml_reader
        label_collection = ChartDataLabelCollection(chart, series)

        if series is not None:
            series.set_has_data_labels(True)

        label_pr = label_collection.label_pr
        tag_name = xml_reader.local_name

        if xml_reader.namespace_uri == DocxNamespaces.get_namespace(DocxNamespace.DrawingMLChartEx, False):
            position = AnyXmlReader.read_attribute(xml_reader, "pos", "")
            if stringutil.has_chars(position):
                label_pr.set_property(DmlChartDataLabelAttrs.DLblPos, dmlchartsenum.dml_to_data_label_position(position))

        # Read children
        while xml_reader.read_child(tag_name):
            name = xml_reader.local_name
            if name in ("delete", "dLblPos", "extLst", "numFmt", "separator", "showBubbleSize", "showCatName", "showLeaderLines", "showLegendKey", "showPercent", "showSerName", "showVal", "spPr", "txPr", "leaderLines", "visibility"):
                DmlChartComplexTypesReader_partial_part_3.read_chart_data_label_option(reader, label_pr, False)
            elif name in ("dLbl", "dataLabel"):
                label_collection.add_label(DmlChartComplexTypesReader_partial_part_3.read_chart_data_label(reader, label_pr, series))
            elif name == "dataLabelHidden":
                index = AnyXmlReader.read_int_attribute(xml_reader, "idx", -1)
                if index >= 0:
                    label_collection[index].is_hidden = True
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        label_collection.normalize_after_load()

        return label_collection

    @staticmethod
    def read_chart_data_label_option(reader: DocxDocumentReaderBase, labelPr: DmlChartDataLabelPr, isExtension: bool) -> None:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        xml_reader = reader.xml_reader
        name = xml_reader.local_name

        if name == "delete":
            labelPr.set_property(DmlChartDataLabelAttrs.Delete, xml_reader.read_bool_attribute(True))
        elif name == "dLblPos":
            labelPr.set_property(DmlChartDataLabelAttrs.DLblPos, dmlchartsenum.dml_to_data_label_position(xml_reader.read_attribute("center")))
        elif name == "idx":
            labelPr.set_property(DmlChartDataLabelAttrs.Idx, xml_reader.read_int_attribute(0))
        elif name == "layout":
            labelPr.set_property(DmlChartDataLabelAttrs.Layout, DmlChartComplexTypesReader.read_chart_layout(reader))
        elif name == "numFmt":
            labelPr.set_property(DmlChartDataLabelAttrs.NumFmt, DmlChartComplexTypesReader.read_chart_num_format(xml_reader))
        elif name == "separator":
            labelPr.set_property(DmlChartDataLabelAttrs.Separator, xml_reader.read_string())
        elif name == "showBubbleSize":
            labelPr.set_property(DmlChartDataLabelAttrs.ShowBubbleSize, xml_reader.read_bool_attribute(True))
        elif name == "showCatName":
            labelPr.set_property(DmlChartDataLabelAttrs.ShowCatName, xml_reader.read_bool_attribute(True))
        elif name == "showLegendKey":
            labelPr.set_property(DmlChartDataLabelAttrs.ShowLegendKey, xml_reader.read_bool_attribute(True))
        elif name == "showPercent":
            labelPr.set_property(DmlChartDataLabelAttrs.ShowPercent, xml_reader.read_bool_attribute(True))
        elif name == "showSerName":
            labelPr.set_property(DmlChartDataLabelAttrs.ShowSerName, xml_reader.read_bool_attribute(True))
        elif name == "showVal":
            labelPr.set_property(DmlChartDataLabelAttrs.ShowVal, xml_reader.read_bool_attribute(True))
        elif name == "showLeaderLines":
            labelPr.set_property(DmlChartDataLabelAttrs.ShowLeaderLines, xml_reader.read_bool_attribute(True))
        elif name == "showDataLabelsRange":
            labelPr.set_property(DmlChartDataLabelAttrs.ShowDataLabelsRange, xml_reader.read_bool_attribute(True))
        elif name == "spPr":
            if isExtension:
                shape_properties = DmlChartShapeProperties()
                DmlNodePropertiesReader.read_shape_properties(reader, shape_properties)
                labelPr.set_property(DmlChartDataLabelAttrs.ShapePr, shape_properties)
            else:
                sp_pr = DmlChartSpPr()
                DmlChartComplexTypesReader.read_chart_sp_pr(reader, sp_pr)
                labelPr.set_property(DmlChartDataLabelAttrs.SpPr, sp_pr)
        elif name == "tx":
            labelPr.set_property(DmlChartDataLabelAttrs.Tx, DmlChartComplexTypesReader.read_chart_tx(reader))
        elif name == "txPr":
            tx_pr = DmlChartTxPr()
            DmlChartComplexTypesReader.read_chart_tx_pr(reader, tx_pr)
            labelPr.set_property(DmlChartDataLabelAttrs.TxPr, tx_pr)
        elif name == "leaderLines":
            leader_lines = DmlChartSpPr()
            DmlChartComplexTypesReader_partial_part_3.read_chart_sp_pr_container(reader, leader_lines)
            labelPr.set_property(DmlChartDataLabelAttrs.LeaderLines, leader_lines)
        elif name == "visibility":
            labelPr.set_property(DmlChartDataLabelAttrs.ShowSerName, AnyXmlReader.read_bool_attribute(xml_reader, "seriesName", False))
            labelPr.set_property(DmlChartDataLabelAttrs.ShowCatName, AnyXmlReader.read_bool_attribute(xml_reader, "categoryName", False))
            labelPr.set_property(DmlChartDataLabelAttrs.ShowVal, AnyXmlReader.read_bool_attribute(xml_reader, "value", True))
        elif name == "xForSave":
            labelPr.set_property(DmlChartDataLabelAttrs.XForSave, xml_reader.read_bool_attribute(True))
        elif name == "dlblFieldTable":
            DmlChartComplexTypesReader_partial_part_3.read_data_label_field_table(xml_reader, labelPr)
        elif name == "extLst":
            labelPr.set_property(DmlChartDataLabelAttrs.Extensions, DmlExtensionListReader.read(reader))
        else:
            DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

    @staticmethod
    def read_chart_data_source(reader: DocxDocumentReaderBase, dataSource: DmlChartDataSource) -> None:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        xml_reader = reader.xml_reader
        tag_name = xml_reader.local_name

        # Read children
        while xml_reader.read_child(tag_name):
            if xml_reader.local_name == "AlternateContent":
                DmlChartComplexTypesReader_partial_part_3.read_data_source_alternate_content(reader, dataSource)
            else:
                value_ref = DmlChartComplexTypesReader.read_chart_data_source_value_ref(reader)
                if value_ref is not None:
                    dataSource.value_ref = value_ref

    @staticmethod
    def read_chart_error_bars(reader: DocxDocumentReaderBase) -> DmlChartErrorBars:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        xml_reader = reader.xml_reader
        error_bars = DmlChartErrorBars()

        # Read children
        while xml_reader.read_child("errBars"):
            name = xml_reader.local_name
            if name == "errBarType":
                error_bars.err_bar_type = dmlchartsenum.dml_to_error_bar_type(xml_reader.read_attribute(""))
            elif name == "errDir":
                error_bars.err_dir = dmlchartsenum.dml_to_error_bar_direction(xml_reader.read_attribute(""))
            elif name == "errValType":
                error_bars.err_val_type = dmlchartsenum.dml_to_error_value_type(xml_reader.read_attribute(""))
            elif name == "minus":
                DmlChartComplexTypesReader_partial_part_3.read_chart_data_source(reader, error_bars.minus.data_source)
            elif name == "plus":
                DmlChartComplexTypesReader_partial_part_3.read_chart_data_source(reader, error_bars.plus.data_source)
            elif name == "noEndCap":
                error_bars.no_end_cap = xml_reader.read_bool_attribute(True)
            elif name == "spPr":
                DmlChartComplexTypesReader.read_chart_sp_pr(reader, error_bars.sp_pr)
            elif name == "val":
                error_bars.val = xml_reader.read_double_attribute(0.0)
            elif name == "extLst":
                error_bars.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        return error_bars

    @staticmethod
    def read_chart_ext_data_label_pr(reader: DocxDocumentReaderBase) -> DmlChartDataLabelPr:
        pr = DmlChartDataLabelPr(None, reader.document, False)

        while reader.xml_reader.read_child("ext"):
            DmlChartComplexTypesReader_partial_part_3.read_chart_data_label_option(reader, pr, True)

        return pr

    @staticmethod
    def read_chart_sp_pr_container(reader: DocxDocumentReaderBase, spPr: DmlChartSpPr) -> None:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        tag_name = reader.xml_reader.local_name

        while reader.xml_reader.read_child(tag_name):
            name = reader.xml_reader.local_name
            if name == "spPr":
                DmlChartComplexTypesReader.read_chart_sp_pr(reader, spPr)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(reader.xml_reader)

    @staticmethod
    def read_data_label_field_table(xmlReader: NrxXmlReader, labelPr: DmlChartDataLabelPr) -> None:
        # The property contains a list of field table entries, kept as plain XML.
        tag_name = "dlblFieldTable"

        field_table = []
        xmlReader.read_child(tag_name)

        while xmlReader.local_name != tag_name:
            xml_text = xmlutilpal.read_outer_xml(xmlReader.underlying_reader)
            field_table.append(xml_text)

        if len(field_table) > 0:
            labelPr.set_property(DmlChartDataLabelAttrs.FieldTable, field_table)

    @staticmethod
    def read_data_source_alternate_content(reader: DocxDocumentReaderBase, dataSource: DmlChartDataSource) -> None:
        xml_reader = reader.xml_reader
        tag_name = xml_reader.local_name

        while xml_reader.read_child(tag_name):
            name = xml_reader.local_name
            if name == "Choice":
                DmlChartComplexTypesReader_partial_part_3.read_data_source_alternate_content_choice(reader, dataSource)
            elif name == "Fallback":
                DmlChartComplexTypesReader_partial_part_3.read_data_source_alternate_content_fallback(reader, dataSource)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

    @staticmethod
    def read_data_source_alternate_content_choice(reader: DocxDocumentReaderBase, dataSource: DmlChartDataSource) -> None:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        xml_reader = reader.xml_reader

        while xml_reader.read_child("Choice"):
            value_ref = DmlChartComplexTypesReader.read_chart_data_source_value_ref(reader)
            if value_ref is not None:
                dataSource.value_ref = value_ref

    @staticmethod
    def read_data_source_alternate_content_fallback(reader: DocxDocumentReaderBase, dataSource: DmlChartDataSource) -> None:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader


        xml_reader = reader.xml_reader

        while xml_reader.read_child("Fallback"):
            value_ref = DmlChartComplexTypesReader.read_chart_data_source_value_ref(reader)
            if value_ref is not None:
                dataSource.fallback_value_ref = value_ref