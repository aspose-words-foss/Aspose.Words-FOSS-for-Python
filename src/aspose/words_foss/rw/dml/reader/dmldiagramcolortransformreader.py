from __future__ import annotations
from aspose.words_foss.rw.dml.reader.dmlcolorreader import DmlColorReader
from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlcolortransformationstylelabel import DmlColorTransformationStyleLabel
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramcolors import DmlDiagramColors
    from aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramcolortransform import DmlDiagramColorTransform
    from aspose.words_foss.rw.dml.reader.dmldiagramcomplextypesreader import DmlDiagramComplexTypesReader
    from aspose.words_foss.rw.dml.dmldiagramenum import dml_to_color_application_method
    from aspose.words_foss.rw.dml.dmldiagramenum import dml_to_hue_direction
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
else:
    DmlColorTransformationStyleLabel = _lazy_import(globals(), 'DmlColorTransformationStyleLabel', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlcolortransformationstylelabel', 'DmlColorTransformationStyleLabel')
    DmlDiagramColors = _lazy_import(globals(), 'DmlDiagramColors', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramcolors', 'DmlDiagramColors')
    DmlDiagramColorTransform = _lazy_import(globals(), 'DmlDiagramColorTransform', 'aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramcolortransform', 'DmlDiagramColorTransform')
    DmlDiagramComplexTypesReader = _lazy_import(globals(), 'DmlDiagramComplexTypesReader', 'aspose.words_foss.rw.dml.reader.dmldiagramcomplextypesreader', 'DmlDiagramComplexTypesReader')
    dml_to_color_application_method = _lazy_import(globals(), 'dml_to_color_application_method', 'aspose.words_foss.rw.dml.dmldiagramenum', 'dml_to_color_application_method')
    dml_to_hue_direction = _lazy_import(globals(), 'dml_to_hue_direction', 'aspose.words_foss.rw.dml.dmldiagramenum', 'dml_to_hue_direction')


class DmlDiagramColorTransformReader(DmlReaderBase):
    def __init__(self, reader: DocxDocumentReaderBase, complianceInfo: OoxmlComplianceInfo) -> None:
        self.__document_reader: DocxDocumentReaderBase = reader
        self.__xml_reader: NrxXmlReader = reader.xml_reader
        self.__compliance_info: OoxmlComplianceInfo = complianceInfo

    @staticmethod
    def read(reader: DocxDocumentReaderBase, complianceInfo: OoxmlComplianceInfo) -> DmlDiagramColorTransform:
        color_transform_reader = DmlDiagramColorTransformReader(reader, complianceInfo)
        return color_transform_reader.read_code()

    def read_code(self) -> DmlDiagramColorTransform:
        if self.__xml_reader.local_name != "colorsDef":
            return None

        transform = DmlDiagramColorTransform()
        transform.unique_id = self.__xml_reader.read_attribute("uniqueId", "")
        transform.min_version = self.__xml_reader.read_attribute("minVer", "")

        label_list = []
        titles = []
        descriptions = []
        while self.__xml_reader.read_child("colorsDef"):
            name = self.__xml_reader.local_name
            if name == "title":
                titles.append(DmlDiagramComplexTypesReader.read_string(self.__xml_reader))
            elif name == "desc":
                descriptions.append(DmlDiagramComplexTypesReader.read_string(self.__xml_reader))
            elif name == "catLst":
                transform.categories = DmlDiagramComplexTypesReader.read_categories(self.__xml_reader)
            elif name == "styleLbl":
                label_list.append(self.read_style_label())
            elif name == "extLst":
                transform.extensions = DmlExtensionListReader.read(self.__document_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__xml_reader)

        transform.style_labels = list(label_list)
        transform.titles = list(titles)
        transform.descriptions = list(descriptions)

        return transform

    def read_colors(self) -> DmlDiagramColors:
        tag = self.__xml_reader.local_name

        colors = DmlDiagramColors()
        colors.color_application_method = dml_to_color_application_method(
            self.__xml_reader.read_attribute("meth", "span"))
        colors.hue_direction = dml_to_hue_direction(
            self.__xml_reader.read_attribute("hueDir", "cw"))

        color_list = []
        while self.__xml_reader.read_child(tag):
            color = DmlColorReader.read(self.__xml_reader, self.__compliance_info)
            if color is not None:
                color_list.append(color)
        colors.colors = list(color_list)

        return colors

    def read_style_label(self) -> DmlColorTransformationStyleLabel:
        label = DmlColorTransformationStyleLabel()
        label.name = self.__xml_reader.read_attribute("name", "")

        while self.__xml_reader.read_child("styleLbl"):
            name = self.__xml_reader.local_name
            if name == "fillClrLst":
                label.fill_color_list = self.read_colors()
            elif name == "linClrLst":
                label.line_color_list = self.read_colors()
            elif name == "effectClrLst":
                label.effect_color_list = self.read_colors()
            elif name == "txLinClrLst":
                label.text_line_color_list = self.read_colors()
            elif name == "txFillClrLst":
                label.text_fill_color_list = self.read_colors()
            elif name == "txEffectClrLst":
                label.text_effect_color_list = self.read_colors()
            elif name == "extLst":
                label.extensions = DmlExtensionListReader.read(self.__document_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__xml_reader)
        return label