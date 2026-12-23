from __future__ import annotations
from dotnet.exceptions import Exception
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.rw.dml.reader.dmlnodepropertiesreader import DmlNodePropertiesReader
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvprconnectionshape import DmlNvPrConnectionShape
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvprshape import DmlNvPrShape
    from aspose.words_foss.model.drawing.core.dml.dmlshape import DmlShape
    from aspose.words_foss.rw.dml.reader.dmlshapestylereader import DmlShapeStyleReader
    from aspose.words_foss.model.drawing.core.dml.text.dmltextshape import DmlTextShape
    from aspose.words_foss.rw.dml.reader.dmltextshapereader import DmlTextShapeReader
    from aspose.words_foss.rw.dml.reader.dmltransformreader import DmlTransformReader
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.rw.dml import dmldiagramenum
    from aspose.words_foss.rw.docx.reader import docxreaderfactory
else:
    DmlNodePropertiesReader = _lazy_import(globals(), 'DmlNodePropertiesReader', 'aspose.words_foss.rw.dml.reader.dmlnodepropertiesreader', 'DmlNodePropertiesReader')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    DmlNvPrConnectionShape = _lazy_import(globals(), 'DmlNvPrConnectionShape', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvprconnectionshape', 'DmlNvPrConnectionShape')
    DmlNvPrShape = _lazy_import(globals(), 'DmlNvPrShape', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvprshape', 'DmlNvPrShape')
    DmlShape = _lazy_import(globals(), 'DmlShape', 'aspose.words_foss.model.drawing.core.dml.dmlshape', 'DmlShape')
    DmlShapeStyleReader = _lazy_import(globals(), 'DmlShapeStyleReader', 'aspose.words_foss.rw.dml.reader.dmlshapestylereader', 'DmlShapeStyleReader')
    DmlTextShape = _lazy_import(globals(), 'DmlTextShape', 'aspose.words_foss.model.drawing.core.dml.text.dmltextshape', 'DmlTextShape')
    DmlTextShapeReader = _lazy_import(globals(), 'DmlTextShapeReader', 'aspose.words_foss.rw.dml.reader.dmltextshapereader', 'DmlTextShapeReader')
    DmlTransformReader = _lazy_import(globals(), 'DmlTransformReader', 'aspose.words_foss.rw.dml.reader.dmltransformreader', 'DmlTransformReader')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    dmldiagramenum = _lazy_import(globals(), 'dmldiagramenum', 'aspose.words_foss.rw.dml', 'dmldiagramenum')
    docxreaderfactory = _lazy_import(globals(), 'docxreaderfactory', 'aspose.words_foss.rw.docx.reader', 'docxreaderfactory')


class DmlShapeReader(DmlReaderBase):
    def __init__(self, reader: DocxDocumentReaderBase) -> None:
        self.__document_reader: DocxDocumentReaderBase = reader
        self.__shape: Shape | None = None

    @property
    def compliance_info(self) -> OoxmlComplianceInfo:
        return self.__document_reader.compliance_info

    @property
    def xml_reader(self) -> NrxXmlReader:
        return self.__document_reader.xml_reader

    @staticmethod
    def read(reader: DocxDocumentReaderBase) -> Shape:
        shape_reader = DmlShapeReader(reader)
        return shape_reader.read_core()

    def read_core(self) -> Shape:
        try:
            if self.xml_reader.local_name not in ("sp", "wsp", "cxnSp"):
                return None
            self.read_shape()
            return self.__shape
        except Exception as e:
            # We are failed to read shape from xml.
            # Lets warn and rollback made changes, removing partially read shape.
            self.warn_shape_ignored(self.xml_reader, e.message)
            cur_container = self.__document_reader.cur_container
            self.__document_reader.pop_container(NodeType.Shape)
            cur_container.remove()
            return None

    def read_shape(self) -> None:
        shape_tag = self.xml_reader.local_name
        self.__shape = Shape(self.__document_reader.document, ShapeMarkupLanguage.Dml)
        self.__document_reader.add_and_push_container(self.__shape)
        dml_shape_node = DmlShape(self.get_shape_type(shape_tag))
        self.__shape.dml_node = dml_shape_node

        # Set IsDrawingExtensions because there is ISO 29500 extension Wordprocessing shape.
        if dml_shape_node.dml_node_type == DmlNodeType.WordprocessingShape:
            self.compliance_info.is_drawing_extensions = True

        dml_shape_node.normal_east_asian_flow = self.xml_reader.read_bool_attribute(
            "normalEastAsianFlow", False)

        # Read model Id for diagram drawing shapes.
        dml_shape_node.model_id = dmldiagramenum.dml_to_model_id(
            self.xml_reader.read_attribute("modelId", ""))
        self.xml_reader.move_to_element()

        while self.xml_reader.read_child(shape_tag):
            tag = self.xml_reader.local_name
            if tag == "spPr":
                DmlNodePropertiesReader.read_shape_properties(self.__document_reader, dml_shape_node)
            elif tag == "style":
                dml_shape_node.style = DmlShapeStyleReader.read(self.xml_reader, self.compliance_info)
            elif tag == "txbx":
                self.read_textbox()
            elif tag == "linkedTxbx":
                self.__shape.linked_textbox_id = self.xml_reader.read_int_attribute("id", 0)
                self.__shape.linked_textbox_seq = self.xml_reader.read_int_attribute("seq", 0)
            elif tag == "txSp":
                dml_shape_node.text_shape = DmlTextShapeReader.read(self.__document_reader)
            elif tag == "txBody":
                # txBody element occur directly in sp element in chart's drawing,
                # so simply generate text shape to handle it.
                if dml_shape_node.text_shape is None:
                    dml_shape_node.text_shape = DmlTextShape()
                DmlTextShapeReader.read_text_body(
                    self.__document_reader, dml_shape_node.text_shape.text_body, "txBody")
            elif tag == "bodyPr":
                # bodyPr element occur directly in wsp element in chart's drawing,
                # so simply generate text shape to handle it.
                if dml_shape_node.text_shape is None:
                    dml_shape_node.text_shape = DmlTextShape()
                DmlTextShapeReader.read_text_body_properties(
                    self.__document_reader,
                    dml_shape_node.text_shape.text_body.properties,
                    self.compliance_info)
            elif tag == "txXfrm":
                # I did not found this element in the specification,
                # but it seems it defines target rectangle of the text shape.
                if dml_shape_node.text_shape is None:
                    dml_shape_node.text_shape = DmlTextShape()
                dml_shape_node.text_shape.transform = DmlTransformReader.read_transform(
                    self.xml_reader, self.compliance_info)
            elif tag == "nvSpPr":
                if dml_shape_node.non_visual_pr is None:
                    dml_shape_node.non_visual_pr = DmlNvPrShape()
                DmlNodePropertiesReader.read_non_visual_properties(
                    dml_shape_node.non_visual_pr, self.__document_reader)
            elif tag == "nvCxnSpPr":
                if dml_shape_node.non_visual_pr is None:
                    dml_shape_node.non_visual_pr = DmlNvPrConnectionShape()
                DmlNodePropertiesReader.read_non_visual_properties(
                    dml_shape_node.non_visual_pr, self.__document_reader)
            elif tag == "cNvPr":
                if dml_shape_node.non_visual_pr is None:
                    if dml_shape_node.dml_node_type == DmlNodeType.ConnectorShape:
                        dml_shape_node.non_visual_pr = DmlNvPrConnectionShape()
                    else:
                        dml_shape_node.non_visual_pr = DmlNvPrShape()
                dml_shape_node.non_visual_pr.nv_drawing_properties = \
                    DmlNodePropertiesReader.read_non_visual_drawing_properties(self.__document_reader)
            elif tag == "cNvSpPr":
                if dml_shape_node.non_visual_pr is None:
                    dml_shape_node.non_visual_pr = DmlNvPrShape()
                dml_shape_node.non_visual_pr.c_nv_properties = \
                    DmlNodePropertiesReader.read_non_visual_connector_properties(self.__document_reader)
            elif tag == "cNvCnPr":
                if dml_shape_node.non_visual_pr is None:
                    dml_shape_node.non_visual_pr = DmlNvPrConnectionShape()
                dml_shape_node.non_visual_pr.c_nv_properties = \
                    DmlNodePropertiesReader.read_non_visual_connector_properties(self.__document_reader)
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)

        self.__document_reader.pop_container(NodeType.Shape)

    def read_textbox(self) -> None:
        self.__shape.textbox_id = self.xml_reader.read_int_attribute("id", 0)
        while self.xml_reader.read_child("txbx"):
            if self.xml_reader.local_name == "txbxContent":  # w:txbxContent
                docxreaderfactory.story_reader().read(
                    self.__document_reader, self.__document_reader.cur_container)
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)