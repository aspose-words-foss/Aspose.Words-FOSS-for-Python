from __future__ import annotations
from aspose.words_foss.rw.dml.reader.dmlcolorreader import DmlColorReader
from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartcolorstyle import DmlChartColorStyle
    from aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartcolorstylevariation import DmlChartColorStyleVariation
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
else:
    DmlChartColorStyle = _lazy_import(globals(), 'DmlChartColorStyle', 'aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartcolorstyle', 'DmlChartColorStyle')
    DmlChartColorStyleVariation = _lazy_import(globals(), 'DmlChartColorStyleVariation', 'aspose.words_foss.model.drawing.charts.core.complextypes.style.dmlchartcolorstylevariation', 'DmlChartColorStyleVariation')


class DmlChartColorStyleReader(DmlReaderBase):
    def __init__(self) -> None:
        super().__init__()

    @staticmethod
    def read(reader: DocxDocumentReaderBase) -> DmlChartColorStyle:
        if reader.xml_reader.local_name != "colorStyle":
            return None

        color_style = DmlChartColorStyle()

        DmlChartColorStyleReader.read_attributes(reader.xml_reader, color_style)
        DmlChartColorStyleReader.read_children(reader, color_style)

        return color_style

    @staticmethod
    def read_attributes(xmlReader: NrxXmlReader, colorStyle: DmlChartColorStyle) -> None:
        while xmlReader.move_to_next_attribute():
            name = xmlReader.local_name
            if name == "meth":
                colorStyle.method = xmlReader.value
            elif name == "id":
                colorStyle.id = xmlReader.value
            else:
                DmlReaderBase.warn_unexpected(xmlReader)
        xmlReader.move_to_element()

    @staticmethod
    def read_children(reader: DocxDocumentReaderBase, colorStyle: DmlChartColorStyle) -> None:
        xml_reader = reader.xml_reader
        colors = []
        variations = []

        while xml_reader.read_child("colorStyle"):
            name = xml_reader.local_name
            if name == "variation":
                variation = DmlChartColorStyleVariation()
                variation.color_modifiers = DmlColorReader.read_modifiers(xml_reader, reader.compliance_info)
                variations.append(variation)
            elif name == "extLst":
                colorStyle.extensions = DmlExtensionListReader.read(reader)
            else:
                color = DmlColorReader.read(xml_reader, reader.compliance_info)
                if color is not None:
                    colors.append(color)

        if len(colors) > 0:
            colorStyle.colors = list(colors)

        if len(variations) > 0:
            colorStyle.variations = list(variations)