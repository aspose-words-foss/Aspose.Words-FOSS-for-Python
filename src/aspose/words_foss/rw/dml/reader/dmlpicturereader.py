from __future__ import annotations
from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.rw.dml.reader.dmlfillreader import DmlFillReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidCastException
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill import DmlBlipFill
    from aspose.words_foss.rw.dml.reader.dmlnodepropertiesreader import DmlNodePropertiesReader
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvprpicture import DmlNvPrPicture
    from aspose.words_foss.model.drawing.core.dml.dmlpicture import DmlPicture
    from aspose.words_foss.model.drawing.core.dml.dmlshapebase import DmlShapeBase
    from aspose.words_foss.rw.dml.reader.dmlshapestylereader import DmlShapeStyleReader
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
else:
    InvalidCastException = _lazy_import(globals(), 'InvalidCastException', 'dotnet.exceptions', 'InvalidCastException')
    DmlBlipFill = _lazy_import(globals(), 'DmlBlipFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill', 'DmlBlipFill')
    DmlNodePropertiesReader = _lazy_import(globals(), 'DmlNodePropertiesReader', 'aspose.words_foss.rw.dml.reader.dmlnodepropertiesreader', 'DmlNodePropertiesReader')
    DmlNvPrPicture = _lazy_import(globals(), 'DmlNvPrPicture', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvprpicture', 'DmlNvPrPicture')
    DmlPicture = _lazy_import(globals(), 'DmlPicture', 'aspose.words_foss.model.drawing.core.dml.dmlpicture', 'DmlPicture')
    DmlShapeStyleReader = _lazy_import(globals(), 'DmlShapeStyleReader', 'aspose.words_foss.rw.dml.reader.dmlshapestylereader', 'DmlShapeStyleReader')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')


class DmlPictureReader(DmlReaderBase):
    def __init__(self, reader: DocxDocumentReaderBase) -> None:
        super().__init__()
        self.__picture: Shape = None
        self.__document_reader: DocxDocumentReaderBase = reader

    @staticmethod
    def read(reader: DocxDocumentReaderBase) -> Shape:
        picture_builder = DmlPictureReader(reader)
        return picture_builder.read_core()

    def read_alternate_content(self, shape: DmlShapeBase) -> None:
        while self.xml_reader.read_child("AlternateContent"):
            local_name = self.xml_reader.local_name
            if local_name == "Choice":
                # Ignore it for now: the Requires attribute selects a Choice
                # by the namespaces the consumer understands.
                self.warn_not_supported_and_ignore_element(self.xml_reader)
            elif local_name == "Fallback":
                # Always take Fallback for rendering: it is the appropriate
                # alternative representation of Choice.
                self.read_fallback(shape)
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)

    def read_core(self) -> Shape:
        try:
            if self.xml_reader.local_name != "pic":
                return None
            self.read_picture()
            return self.__picture
        except Exception:
            # We are failed to read shape from xml.
            # In the case null will be returned to a client.
            return None

    def read_fallback(self, shape: DmlShapeBase) -> None:
        while self.xml_reader.read_child("Fallback"):
            if self.xml_reader.local_name == "blipFill":
                if not isinstance(shape, DmlPicture):
                    raise InvalidCastException(
                        f"Unable to cast object of type '{type(shape).__name__}' to type 'DmlPicture'.")
                blip_fill = DmlFillReader.read(self.__document_reader)
                if blip_fill is not None and not isinstance(blip_fill, DmlBlipFill):
                    raise InvalidCastException(
                        f"Unable to cast object of type '{type(blip_fill).__name__}' to type 'DmlBlipFill'.")
                shape.blip_fill = blip_fill
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)

    def read_picture(self) -> None:
        self.__picture = Shape(self.__document_reader.document, ShapeMarkupLanguage.Dml)
        self.__document_reader.add_and_push_container(self.__picture)
        dml_picture = DmlPicture()
        self.__picture.dml_node = dml_picture
        shape_tag = self.xml_reader.local_name
        while self.xml_reader.read_child(shape_tag):
            local_name = self.xml_reader.local_name
            if local_name == "blipFill":
                blip_fill = DmlFillReader.read(self.__document_reader)
                if blip_fill is not None and not isinstance(blip_fill, DmlBlipFill):
                    raise InvalidCastException(
                        f"Unable to cast object of type '{type(blip_fill).__name__}' to type 'DmlBlipFill'.")
                dml_picture.blip_fill = blip_fill
            elif local_name == "spPr":
                DmlNodePropertiesReader.read_shape_properties(self.__document_reader, dml_picture)
            elif local_name == "style":
                dml_picture.style = DmlShapeStyleReader.read(
                    self.xml_reader, self.__document_reader.compliance_info)
            elif local_name == "nvPicPr":
                dml_picture.non_visual_pr = DmlNvPrPicture()
                DmlNodePropertiesReader.read_non_visual_properties(
                    dml_picture.non_visual_pr, self.__document_reader)
            elif local_name == "extLst":
                dml_picture.extensions = DmlExtensionListReader.read(self.__document_reader)
            elif local_name == "AlternateContent":
                self.read_alternate_content(dml_picture)
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)
        self.__document_reader.pop_container(NodeType.Shape)

    @property
    def xml_reader(self) -> NrxXmlReader:
        return self.__document_reader.xml_reader