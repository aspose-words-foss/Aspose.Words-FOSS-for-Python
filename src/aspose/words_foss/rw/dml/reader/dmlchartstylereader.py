from __future__ import annotations
import math

from aspose.words_foss.rw.dml.reader.dmlcolorreader import DmlColorReader
from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.stringtointdictionary import StringToIntDictionary
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.themes.defaultshapeproperties import DefaultShapeProperties
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartfontreference import DmlChartFontReference
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartmarkerlayout import DmlChartMarkerLayout
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyle import DmlChartStyle
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyleitem import DmlChartStyleItem
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstylecolor import DmlChartStyleColor
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyleentry import DmlChartStyleEntry
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstylereference import DmlChartStyleReference
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    from aspose.words_foss.rw.dml.reader.dmlnodepropertiesreader import DmlNodePropertiesReader
    from aspose.words_foss.model.drawing.core.dml.text.dmlrunproperties import DmlRunProperties
    from aspose.words_foss.model.drawing.core.dml.styles.dmlstylereferencebase import DmlStyleReferenceBase
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbodyproperties import DmlTextBodyProperties
    from aspose.words_foss.rw.dml.reader.dmltextshapereader import DmlTextShapeReader
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    StringToIntDictionary = _lazy_import(globals(), 'StringToIntDictionary', 'aspose.foundation.collections.auto.stringtointdictionary', 'StringToIntDictionary')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DefaultShapeProperties = _lazy_import(globals(), 'DefaultShapeProperties', 'aspose.words_foss.model.themes.defaultshapeproperties', 'DefaultShapeProperties')
    DmlChartFontReference = _lazy_import(globals(), 'DmlChartFontReference', 'aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartfontreference', 'DmlChartFontReference')
    DmlChartMarkerLayout = _lazy_import(globals(), 'DmlChartMarkerLayout', 'aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartmarkerlayout', 'DmlChartMarkerLayout')
    DmlChartStyle = _lazy_import(globals(), 'DmlChartStyle', 'aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyle', 'DmlChartStyle')
    DmlChartStyleItem = _lazy_import(globals(), 'DmlChartStyleItem', 'aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyleitem', 'DmlChartStyleItem')
    DmlChartStyleColor = _lazy_import(globals(), 'DmlChartStyleColor', 'aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstylecolor', 'DmlChartStyleColor')
    DmlChartStyleEntry = _lazy_import(globals(), 'DmlChartStyleEntry', 'aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstyleentry', 'DmlChartStyleEntry')
    DmlChartStyleReference = _lazy_import(globals(), 'DmlChartStyleReference', 'aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartstylereference', 'DmlChartStyleReference')
    dmlenum = _lazy_import(globals(), 'dmlenum', 'aspose.words_foss.model.drawing.core.dml', 'dmlenum')
    DmlNodePropertiesReader = _lazy_import(globals(), 'DmlNodePropertiesReader', 'aspose.words_foss.rw.dml.reader.dmlnodepropertiesreader', 'DmlNodePropertiesReader')
    DmlRunProperties = _lazy_import(globals(), 'DmlRunProperties', 'aspose.words_foss.model.drawing.core.dml.text.dmlrunproperties', 'DmlRunProperties')
    DmlTextBodyProperties = _lazy_import(globals(), 'DmlTextBodyProperties', 'aspose.words_foss.model.drawing.core.dml.text.dmltextbodyproperties', 'DmlTextBodyProperties')
    DmlTextShapeReader = _lazy_import(globals(), 'DmlTextShapeReader', 'aspose.words_foss.rw.dml.reader.dmltextshapereader', 'DmlTextShapeReader')


class DmlChartStyleReader(DmlReaderBase):
    __static_init_arg_1: list[int] = [
    0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25,
    26, 27, 28, 29,
]
    __static_init_arg_0: list[str] = [
    'axisTitle', 'categoryAxis', 'chartArea', 'dataLabel', 'dataLabelCallout', 'dataPoint',
    'dataPoint3D', 'dataPointLine', 'dataPointMarker', 'dataPointWireframe', 'dataTable', 'downBar',
    'dropLine', 'errorBar', 'floor', 'gridlineMajor', 'gridlineMinor', 'hiLoLine', 'leaderLine',
    'legend', 'plotArea', 'plotArea3D', 'seriesAxis', 'seriesLine', 'title', 'trendline',
    'trendlineLabel', 'upBar', 'valueAxis', 'wall',
]
    __element_to_style_item_map: StringToIntDictionary

    def __init__(self) -> None:
        super().__init__()

    @classmethod
    def _static_init(cls) -> None:
        cls.__element_to_style_item_map = StringToIntDictionary()

        for table_index in range(len(cls.__static_init_arg_0)):
            cls.__element_to_style_item_map.add(
                cls.__static_init_arg_0[table_index], cls.__static_init_arg_1[table_index])


    @staticmethod
    def read(reader: DocxDocumentReaderBase) -> DmlChartStyle:
        if reader.xml_reader.local_name != "chartStyle":
            return None

        style = DmlChartStyle()

        DmlChartStyleReader.read_attributes(reader.xml_reader, style)
        DmlChartStyleReader.read_children(reader, style)

        return style

    @staticmethod
    def read_attributes(xmlReader: NrxXmlReader, style: DmlChartStyle) -> None:
        while xmlReader.move_to_next_attribute():
            if xmlReader.local_name == "id":
                style.id = xmlReader.value
            else:
                DmlReaderBase.warn_unexpected(xmlReader)
        xmlReader.move_to_element()

    @staticmethod
    def read_children(reader: DocxDocumentReaderBase, style: DmlChartStyle) -> None:
        xmlReader = reader.xml_reader

        while xmlReader.read_child("chartStyle"):
            local_name = xmlReader.local_name
            if local_name == "dataPointMarkerLayout":
                style.data_point_marker_layout = DmlChartStyleReader.read_marker_layout(xmlReader)
            elif local_name == "extLst":
                style.extensions = DmlExtensionListReader.read(reader)
            else:
                if DmlChartStyleReader.__element_to_style_item_map.contains_key(local_name):
                    item = DmlChartStyleItem(
                        DmlChartStyleReader.__element_to_style_item_map[local_name])
                    style[item] = DmlChartStyleReader.read_style_entry(reader)
                else:
                    DmlReaderBase.warn_unexpected_and_ignore_element(xmlReader)

    @staticmethod
    def read_font_reference(reader: DocxDocumentReaderBase) -> DmlChartFontReference:
        font_reference = DmlChartFontReference()

        idx_value = reader.xml_reader.read_attribute("idx", "")
        font_reference.font_collection_index = dmlenum.dml_to_font_collection_index(idx_value)

        font_reference.modifiers = DmlChartStyleReader.read_reference_modifiers(reader.xml_reader)
        DmlChartStyleReader.read_reference_color(reader, font_reference)

        return font_reference

    @staticmethod
    def read_marker_layout(xmlReader: NrxXmlReader) -> DmlChartMarkerLayout:
        marker_layout = DmlChartMarkerLayout()

        marker_layout.symbol = xmlReader.read_attribute("symbol", "")
        marker_layout.size = xmlReader.read_int_attribute("size", 0)

        return marker_layout

    @staticmethod
    def read_reference_color(reader: DocxDocumentReaderBase, styleReference: DmlStyleReferenceBase) -> None:
        xmlReader = reader.xml_reader
        current_tag_name = xmlReader.local_name

        while xmlReader.read_child(current_tag_name):
            if xmlReader.local_name == "styleClr":
                styleReference.color = DmlChartStyleReader.read_style_color(reader)
            else:
                color = DmlColorReader.read(xmlReader, reader.compliance_info)
                # Reader returns None if it founds unknown tag. We filter None value to disable
                # overwriting of already initialized Color property by None values.
                if color is not None:
                    styleReference.color = color

    @staticmethod
    def read_reference_modifiers(xmlReader: NrxXmlReader) -> list[str]:
        modifiers = xmlReader.read_attribute("mods", "")
        return modifiers.split(" ") if stringutil.has_chars(modifiers) else None

    @staticmethod
    def read_style_color(reader: DocxDocumentReaderBase) -> DmlChartStyleColor:
        color = DmlChartStyleColor()
        color.value = reader.xml_reader.read_attribute("")
        color.color_modifiers = DmlColorReader.read_modifiers(reader.xml_reader, reader.compliance_info)
        return color

    @staticmethod
    def read_style_entry(reader: DocxDocumentReaderBase) -> DmlChartStyleEntry:
        xmlReader = reader.xml_reader
        style_entry = DmlChartStyleEntry()
        tag_name = xmlReader.local_name

        while xmlReader.move_to_next_attribute():
            if xmlReader.local_name == "mods":
                style_entry.modifiers = xmlReader.value.split(" ")
            else:
                DmlReaderBase.warn_unexpected(xmlReader)

        xmlReader.move_to_element()
        while xmlReader.read_child(tag_name):
            local_name = xmlReader.local_name
            if local_name == "lnRef":
                style_entry.line_reference = DmlChartStyleReader.read_style_reference(reader)
            elif local_name == "lineWidthScale":
                value = formatterpal.try_parse_double_invariant(xmlReader.read_string())
                if not math.isnan(value):
                    style_entry.line_width_scale = value
            elif local_name == "fillRef":
                style_entry.fill_reference = DmlChartStyleReader.read_style_reference(reader)
            elif local_name == "effectRef":
                style_entry.effect_reference = DmlChartStyleReader.read_style_reference(reader)
            elif local_name == "fontRef":
                style_entry.font_reference = DmlChartStyleReader.read_font_reference(reader)
            elif local_name == "spPr":
                style_entry.shape_pr = DefaultShapeProperties()
                DmlNodePropertiesReader.read_shape_properties(reader, style_entry.shape_pr)
            elif local_name == "defRPr":
                style_entry.default_run_pr = DmlRunProperties()
                DmlTextShapeReader.read_run_properties(style_entry.default_run_pr, reader)
            elif local_name == "bodyPr":
                style_entry.text_body_pr = DmlTextBodyProperties()
                DmlTextShapeReader.read_text_body_properties(
                    reader, style_entry.text_body_pr, reader.compliance_info)
            elif local_name == "extLst":
                style_entry.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xmlReader)

        return style_entry

    @staticmethod
    def read_style_reference(reader: DocxDocumentReaderBase) -> DmlChartStyleReference:
        xmlReader = reader.xml_reader
        style_reference = DmlChartStyleReference()

        style_reference.style_matrix_index = xmlReader.read_int_attribute("idx", 0)
        style_reference.modifiers = DmlChartStyleReader.read_reference_modifiers(xmlReader)
        DmlChartStyleReader.read_reference_color(reader, style_reference)

        return style_reference


DmlChartStyleReader._static_init()