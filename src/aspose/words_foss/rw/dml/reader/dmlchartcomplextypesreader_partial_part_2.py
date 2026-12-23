from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml import dmlchartsenum
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartformula import DmlChartFormula
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmanuallayout import DmlChartManualLayout
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumformat import DmlChartNumFormat
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttrendline import DmlChartTrendline
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttrendlinelabel import DmlChartTrendlineLabel
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttx import DmlChartTx
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection import DmlChartValueCollection
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalueref import DmlChartValueRef
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype import DmlChartValueType
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbody import DmlTextBody
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbodyproperties import DmlTextBodyProperties
    from aspose.words_foss.rw.dml.reader.dmltextshapereader import DmlTextShapeReader
else:
    dmlchartsenum = _lazy_import(globals(), 'dmlchartsenum', 'aspose.words_foss.rw.dml', 'dmlchartsenum')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    DmlChartFormula = _lazy_import(globals(), 'DmlChartFormula', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartformula', 'DmlChartFormula')
    DmlChartManualLayout = _lazy_import(globals(), 'DmlChartManualLayout', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmanuallayout', 'DmlChartManualLayout')
    DmlChartNumFormat = _lazy_import(globals(), 'DmlChartNumFormat', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartnumformat', 'DmlChartNumFormat')
    DmlChartTrendline = _lazy_import(globals(), 'DmlChartTrendline', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttrendline', 'DmlChartTrendline')
    DmlChartTrendlineLabel = _lazy_import(globals(), 'DmlChartTrendlineLabel', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttrendlinelabel', 'DmlChartTrendlineLabel')
    DmlChartTx = _lazy_import(globals(), 'DmlChartTx', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttx', 'DmlChartTx')
    DmlChartValueCollection = _lazy_import(globals(), 'DmlChartValueCollection', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluecollection', 'DmlChartValueCollection')
    DmlChartValueRef = _lazy_import(globals(), 'DmlChartValueRef', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvalueref', 'DmlChartValueRef')
    DmlChartValueType = _lazy_import(globals(), 'DmlChartValueType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartvaluetype', 'DmlChartValueType')
    DmlTextBody = _lazy_import(globals(), 'DmlTextBody', 'aspose.words_foss.model.drawing.core.dml.text.dmltextbody', 'DmlTextBody')
    DmlTextBodyProperties = _lazy_import(globals(), 'DmlTextBodyProperties', 'aspose.words_foss.model.drawing.core.dml.text.dmltextbodyproperties', 'DmlTextBodyProperties')
    DmlTextShapeReader = _lazy_import(globals(), 'DmlTextShapeReader', 'aspose.words_foss.rw.dml.reader.dmltextshapereader', 'DmlTextShapeReader')

if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr import DmlChartTxPr
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader


class DmlChartComplexTypesReader_partial_part_2:

    @staticmethod
    def get_ref_value_type(tagName: str) -> DmlChartValueType:
        if tagName in ("multiLvlStrRef", "strDim"):
            # strDim is the chartEx schema
            return DmlChartValueType.MultiLvlString
        if tagName == "numDim":
            # numDim is the chartEx schema
            return DmlChartValueType.MultiLvlNumeric
        if tagName == "numRef":
            return DmlChartValueType.Numeric
        if tagName in ("strRef", "datalabelsRange"):
            return DmlChartValueType.String
        return DmlChartValueType.None_

    @staticmethod
    def read_chart_data_labels_range(reader: DocxDocumentReaderBase) -> DmlChartValueRef:
        xml_reader = reader.xml_reader

        value_ref = None
        while xml_reader.read_child("ext"):
            if xml_reader.local_name == "datalabelsRange":
                value_ref = DmlChartComplexTypesReader_partial_part_2.read_chart_val_ref(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        return value_ref

    @staticmethod
    def read_chart_data_source_value_ref(reader: DocxDocumentReaderBase) -> DmlChartValueRef:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        xml_reader = reader.xml_reader

        local_name = xml_reader.local_name
        if local_name == "strLit":
            values = DmlChartValueCollection(DmlChartValueType.String)
            DmlChartComplexTypesReader.read_chart_values_cache(reader, values)
            return DmlChartValueRef(values)
        if local_name == "multiLvlStrLit":
            values = DmlChartValueCollection(DmlChartValueType.MultiLvlString)
            DmlChartComplexTypesReader_partial_part_2.read_chart_multi_lvl_values_cache(reader, values)
            return DmlChartValueRef(values)
        if local_name == "numLit":
            values = DmlChartValueCollection(DmlChartValueType.Numeric)
            DmlChartComplexTypesReader.read_chart_values_cache(reader, values)
            return DmlChartValueRef(values)
        if local_name in ("strRef", "numRef", "multiLvlStrRef", "datalabelsRange"):
            return DmlChartComplexTypesReader_partial_part_2.read_chart_val_ref(reader)
        DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)
        return None

    @staticmethod
    def read_chart_layout(reader: DocxDocumentReaderBase) -> DmlChartManualLayout:
        xml_reader = reader.xml_reader

        # There can be empty 'layout', in this case behavior should be the same as if 'layout' is not set at all.
        # So do not create an instance of DmlChartManualLayout if 'manualLayout' does not exist.
        layout = None

        # Read children
        while xml_reader.read_child("layout"):
            local_name = xml_reader.local_name
            if local_name == "manualLayout":
                layout = DmlChartManualLayout()
                DmlChartComplexTypesReader_partial_part_2.read_chart_manual_layout(reader, layout)
            elif local_name == "extLst":
                DmlReaderBase.warn_not_supported_and_ignore_element(xml_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        return layout

    @staticmethod
    def read_chart_manual_layout(reader: DocxDocumentReaderBase, layout: DmlChartManualLayout) -> None:
        xml_reader = reader.xml_reader

        # Read children
        while xml_reader.read_child("manualLayout"):
            local_name = xml_reader.local_name
            if local_name == "h":
                layout.height = xml_reader.read_double_attribute(0.0)
            elif local_name == "w":
                layout.width = xml_reader.read_double_attribute(0.0)
            elif local_name == "x":
                layout.left = xml_reader.read_double_attribute(0.0)
            elif local_name == "y":
                layout.top = xml_reader.read_double_attribute(0.0)
            elif local_name == "hMode":
                layout.height_mode = dmlchartsenum.dml_to_layout_mode(xml_reader.read_attribute("factor"))
            elif local_name == "wMode":
                layout.width_mode = dmlchartsenum.dml_to_layout_mode(xml_reader.read_attribute("factor"))
            elif local_name == "xMode":
                layout.left_mode = dmlchartsenum.dml_to_layout_mode(xml_reader.read_attribute("factor"))
            elif local_name == "yMode":
                layout.top_mode = dmlchartsenum.dml_to_layout_mode(xml_reader.read_attribute("factor"))
            elif local_name == "layoutTarget":
                layout.layout_target = dmlchartsenum.dml_to_layout_target(xml_reader.read_attribute("outer"))
            elif local_name == "extLst":
                layout.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

    @staticmethod
    def read_chart_multi_lvl_values_cache(reader: DocxDocumentReaderBase, data: DmlChartValueCollection) -> None:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        xml_reader = reader.xml_reader
        tag_name = xml_reader.local_name
        level_index = 0

        # Read children
        while xml_reader.read_child(tag_name):
            local_name = xml_reader.local_name
            if local_name == "ptCount":
                data.value_count = xml_reader.read_int_attribute(0)
            elif local_name == "lvl":
                DmlChartComplexTypesReader.read_level(xml_reader, data, False, level_index)
                level_index += 1
            elif local_name == "extLst":
                data.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

    @staticmethod
    def read_chart_num_format(reader: NrxXmlReader) -> DmlChartNumFormat:
        num_format = DmlChartNumFormat()

        # Read attributes.
        while reader.move_to_next_attribute():
            local_name = reader.local_name
            if local_name == "formatCode":
                num_format.format_code = reader.value
            elif local_name == "sourceLinked":
                num_format.source_linked = reader.value_as_bool
            else:
                DmlReaderBase.warn_unexpected(reader)

        return num_format

    @staticmethod
    def read_chart_trendline(reader: DocxDocumentReaderBase) -> DmlChartTrendline:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        xml_reader = reader.xml_reader
        trendline = DmlChartTrendline()

        # Read children
        while xml_reader.read_child("trendline"):
            local_name = xml_reader.local_name
            if local_name == "backward":
                trendline.backward = xml_reader.read_double_attribute(0.0)
            elif local_name == "dispEq":
                trendline.disp_eq = xml_reader.read_bool_attribute(True)
            elif local_name == "dispRSqr":
                trendline.disp_r_sqr = xml_reader.read_bool_attribute(True)
            elif local_name == "forward":
                trendline.forward = xml_reader.read_double_attribute(0.0)
            elif local_name == "intercept":
                trendline.intercept = xml_reader.read_double_attribute(0.0)
            elif local_name == "name":
                trendline.name = xml_reader.read_string()
            elif local_name == "order":
                trendline.order = xml_reader.read_int_attribute(0)
            elif local_name == "period":
                trendline.period = xml_reader.read_int_attribute(0)
            elif local_name == "spPr":
                DmlChartComplexTypesReader.read_chart_sp_pr(reader, trendline.sp_pr)
            elif local_name == "trendlineLbl":
                trendline.trendline_lbl = DmlChartComplexTypesReader_partial_part_2.read_chart_trendline_lbl(reader)
            elif local_name == "trendlineType":
                trendline.trendline_type = dmlchartsenum.dml_to_trendline_type(xml_reader.read_attribute(""))
            elif local_name == "extLst":
                trendline.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        return trendline

    @staticmethod
    def read_chart_trendline_lbl(reader: DocxDocumentReaderBase) -> DmlChartTrendlineLabel:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        xml_reader = reader.xml_reader
        label = DmlChartTrendlineLabel()

        # Read children
        while xml_reader.read_child("trendlineLbl"):
            local_name = xml_reader.local_name
            if local_name == "layout":
                label.layout = DmlChartComplexTypesReader_partial_part_2.read_chart_layout(reader)
            elif local_name == "numFmt":
                label.num_fmt = DmlChartComplexTypesReader_partial_part_2.read_chart_num_format(xml_reader)
            elif local_name == "spPr":
                DmlChartComplexTypesReader.read_chart_sp_pr(reader, label.sp_pr)
            elif local_name == "tx":
                label.tx = DmlChartComplexTypesReader_partial_part_2.read_chart_tx(reader)
            elif local_name == "txPr":
                DmlChartComplexTypesReader_partial_part_2.read_chart_tx_pr(reader, label.tx_pr)
            elif local_name == "extLst":
                label.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        return label

    @staticmethod
    def read_chart_tx(reader: DocxDocumentReaderBase) -> DmlChartTx:
        xml_reader = reader.xml_reader
        tx = DmlChartTx()

        # Read children
        while xml_reader.read_child("tx"):
            local_name = xml_reader.local_name
            if local_name == "rich":
                tx.rich_text = DmlTextBody()
                DmlTextShapeReader.read_text_body(reader, tx.rich_text, "rich")
            elif local_name == "v":
                tx.plain_text = xml_reader.read_string()
            elif local_name == "strRef":
                tx.str_ref = DmlChartComplexTypesReader_partial_part_2.read_chart_val_ref(reader)
            elif local_name == "txData":
                # 2.24.3.79 CT_TextData [MS-ODRAWXML]
                DmlChartComplexTypesReader_partial_part_2.read_tx_data(reader, tx)
            elif local_name == "extLst":
                tx.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        return tx

    @staticmethod
    def read_chart_tx_pr(reader: DocxDocumentReaderBase, txPr: DmlChartTxPr) -> None:
        while reader.xml_reader.read_child("txPr"):
            local_name = reader.xml_reader.local_name
            if local_name == "bodyPr":
                txPr.body_pr = DmlTextBodyProperties()
                DmlTextShapeReader.read_text_body_properties(reader, txPr.body_pr, reader.compliance_info)
            elif local_name == "lstStyle":
                # According to the specs this element is not supported within chart, but anyway lets read it.
                DmlTextShapeReader.read_list_styles(reader, txPr.lst_style)
            elif local_name == "p":
                paragraph = txPr.add_paragraph()
                DmlTextShapeReader.read_paragraph(paragraph, reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(reader.xml_reader)

    @staticmethod
    def read_chart_val_ref(reader: DocxDocumentReaderBase) -> DmlChartValueRef:
        from aspose.words_foss.rw.dml.reader.dmlchartcomplextypesreader import DmlChartComplexTypesReader

        xml_reader = reader.xml_reader

        tag_name = xml_reader.local_name

        value_type = DmlChartComplexTypesReader_partial_part_2.get_ref_value_type(tag_name)
        data_ref = DmlChartValueRef(value_type)
        level_index = 0

        data_ref.dimension_type = dmlchartsenum.dml_to_dimension_type(
            AnyXmlReader.read_attribute(xml_reader, "type", ""))

        # Read children
        while xml_reader.read_child(tag_name):
            local_name = xml_reader.local_name
            if local_name == "f":
                # The dir attribute of the 2.24.3.28 CT_Formula complex type [MS-ODRAWXML].
                DmlChartComplexTypesReader_partial_part_2.read_formula(xml_reader, data_ref.formula)
            elif local_name == "nf":
                # nf element of the CT_NumericDimension and CT_StringDimension complex types [MS-ODRAWXML]
                DmlChartComplexTypesReader_partial_part_2.read_formula(xml_reader, data_ref.name_formula)
            elif local_name in ("strCache", "dlblRangeCache"):
                DmlChartComplexTypesReader.read_chart_values_cache(reader, data_ref.values)
            elif local_name == "numCache":
                DmlChartComplexTypesReader.read_chart_values_cache(reader, data_ref.values)
            elif local_name == "multiLvlStrCache":
                DmlChartComplexTypesReader_partial_part_2.read_chart_multi_lvl_values_cache(reader, data_ref.values)
            elif local_name == "lvl":
                # lvl element of the CT_NumericDimension and CT_StringDimension complex types [MS-ODRAWXML]
                DmlChartComplexTypesReader.read_level(xml_reader, data_ref.values, tag_name == "numDim", level_index)
                level_index += 1
            elif local_name == "extLst":
                data_ref.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)

        return data_ref

    @staticmethod
    def read_formula(xmlReader: NrxXmlReader, formula: DmlChartFormula) -> None:
        formula.direction = dmlchartsenum.dml_to_formula_direction(
            AnyXmlReader.read_attribute(xmlReader, "dir", ""))
        formula.value = xmlReader.read_string()

    @staticmethod
    def read_tx_data(reader: DocxDocumentReaderBase, tx: DmlChartTx) -> None:
        xml_reader = reader.xml_reader

        # Read children
        while xml_reader.read_child("txData"):
            local_name = xml_reader.local_name
            if local_name == "f":
                tx.formula = DmlChartFormula()
                DmlChartComplexTypesReader_partial_part_2.read_formula(xml_reader, tx.formula)
            elif local_name == "v":
                tx.plain_text = xml_reader.read_string()
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xml_reader)