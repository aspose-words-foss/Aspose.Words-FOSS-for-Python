from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from aspose.words_foss.rw.dml.reader.dmlscene3dreader import DmlScene3DReader
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.reader.dmldiagramcomplextypesreader import DmlDiagramComplexTypesReader
    from aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramstyledefinition import DmlDiagramStyleDefinition
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramtextpr import DmlDiagramTextPr
    from aspose.words_foss.model.drawing.core.dml.text.dmlflattext import DmlFlatText
    from aspose.words_foss.rw.dml.reader.dmlshapestylereader import DmlShapeStyleReader
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlstylelabel import DmlStyleLabel
else:
    DmlDiagramComplexTypesReader = _lazy_import(globals(), 'DmlDiagramComplexTypesReader', 'aspose.words_foss.rw.dml.reader.dmldiagramcomplextypesreader', 'DmlDiagramComplexTypesReader')
    DmlDiagramStyleDefinition = _lazy_import(globals(), 'DmlDiagramStyleDefinition', 'aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramstyledefinition', 'DmlDiagramStyleDefinition')
    DmlDiagramTextPr = _lazy_import(globals(), 'DmlDiagramTextPr', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramtextpr', 'DmlDiagramTextPr')
    DmlFlatText = _lazy_import(globals(), 'DmlFlatText', 'aspose.words_foss.model.drawing.core.dml.text.dmlflattext', 'DmlFlatText')
    DmlShapeStyleReader = _lazy_import(globals(), 'DmlShapeStyleReader', 'aspose.words_foss.rw.dml.reader.dmlshapestylereader', 'DmlShapeStyleReader')
    DmlStyleLabel = _lazy_import(globals(), 'DmlStyleLabel', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlstylelabel', 'DmlStyleLabel')

if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo


class DmlDiagramStylesReader(DmlReaderBase):
    def __init__(self, reader: DocxDocumentReaderBase, complianceInfo: OoxmlComplianceInfo) -> None:
        self.__document_reader = reader
        self.__xml_reader = reader.xml_reader
        self.__compliance_info = complianceInfo

    @staticmethod
    def read(reader: DocxDocumentReaderBase, complianceInfo: OoxmlComplianceInfo) -> DmlDiagramStyleDefinition:
        diagram_styles_reader = DmlDiagramStylesReader(reader, complianceInfo)
        return diagram_styles_reader.read_core()

    def read_core(self) -> DmlDiagramStyleDefinition:
        if self.__xml_reader.local_name != "styleDef":
            return None

        styles = DmlDiagramStyleDefinition()
        styles.unique_id = self.__xml_reader.read_attribute("uniqueId", "")
        styles.min_version = self.__xml_reader.read_attribute("minVer", "")

        label_list: list[DmlStyleLabel] = []
        titles: list = []
        descriptions: list = []
        while self.__xml_reader.read_child("styleDef"):
            name = self.__xml_reader.local_name
            if name == "title":
                titles.append(DmlDiagramComplexTypesReader.read_string(self.__xml_reader))
            elif name == "desc":
                descriptions.append(DmlDiagramComplexTypesReader.read_string(self.__xml_reader))
            elif name == "catLst":
                styles.categories = DmlDiagramComplexTypesReader.read_categories(self.__xml_reader)
            elif name == "styleLbl":
                label_list.append(self.read_style_label())
            elif name == "scene3d":
                styles.scene_3_d = DmlScene3DReader.read_scene_3_d_properties(
                    self.__document_reader, self.__compliance_info)
            elif name == "extLst":
                styles.extensions = DmlExtensionListReader.read(self.__document_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__xml_reader)

        styles.style_labels = list(label_list)
        styles.titles = list(titles)
        styles.descriptions = list(descriptions)

        return styles

    def read_flat_text(self) -> DmlFlatText:
        flat_text = DmlFlatText()
        flat_text.z_coordinate = self.__xml_reader.read_attribute_as_emus("z", 0.0, self.__compliance_info)
        return flat_text

    def read_style_label(self) -> DmlStyleLabel:
        label = DmlStyleLabel()
        label.name = self.__xml_reader.read_attribute("name", "")

        while self.__xml_reader.read_child("styleLbl"):
            name = self.__xml_reader.local_name
            if name == "style":
                label.style = DmlShapeStyleReader.read(self.__xml_reader, self.__compliance_info)
            elif name == "txPr":
                label.text_properties = self.read_text_properties()
            elif name == "scene3d":
                label.scene_3_d = DmlScene3DReader.read_scene_3_d_properties(
                    self.__document_reader, self.__compliance_info)
            elif name == "sp3d":
                label.shape_3_d = DmlScene3DReader.read_shape_3_d_properties(
                    self.__document_reader, self.__compliance_info)
            elif name == "extLst":
                label.extensions = DmlExtensionListReader.read(self.__document_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__xml_reader)

        return label

    def read_text_properties(self) -> DmlDiagramTextPr:
        tx_pr = DmlDiagramTextPr()

        while self.__xml_reader.read_child("txPr"):
            name = self.__xml_reader.local_name
            if name == "flatTx":
                tx_pr.flat_text = self.read_flat_text()
            elif name == "sp3d":
                tx_pr.shape_3_d_properties = DmlScene3DReader.read_shape_3_d_properties(
                    self.__document_reader, self.__compliance_info)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.__xml_reader)

        return tx_pr