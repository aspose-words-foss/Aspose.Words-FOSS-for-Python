from __future__ import annotations
from dotnet.exceptions import XmlException
from aspose.words_foss.model.drawing.core.dml.dmlextensionuri import DataModelExt
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagram import DmlDiagram
    from aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramcolortransform import DmlDiagramColorTransform
    from aspose.words_foss.rw.dml.reader.dmldiagramcolortransformreader import DmlDiagramColorTransformReader
    from aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramdatamodel import DmlDiagramDataModel
    from aspose.words_foss.rw.dml.reader.dmldiagramdatareader import DmlDiagramDataReader
    from aspose.words_foss.rw.dml.reader.dmldiagramdrawingreader import DmlDiagramDrawingReader
    from aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramlayout import DmlDiagramLayout
    from aspose.words_foss.rw.dml.reader.dmldiagramlayoutreader import DmlDiagramLayoutReader
    from aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramstyledefinition import DmlDiagramStyleDefinition
    from aspose.words_foss.rw.dml.reader.dmldiagramstylesreader import DmlDiagramStylesReader
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DmlDiagram = _lazy_import(globals(), 'DmlDiagram', 'aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagram', 'DmlDiagram')
    DmlDiagramColorTransformReader = _lazy_import(globals(), 'DmlDiagramColorTransformReader', 'aspose.words_foss.rw.dml.reader.dmldiagramcolortransformreader', 'DmlDiagramColorTransformReader')
    DmlDiagramDataReader = _lazy_import(globals(), 'DmlDiagramDataReader', 'aspose.words_foss.rw.dml.reader.dmldiagramdatareader', 'DmlDiagramDataReader')
    DmlDiagramDrawingReader = _lazy_import(globals(), 'DmlDiagramDrawingReader', 'aspose.words_foss.rw.dml.reader.dmldiagramdrawingreader', 'DmlDiagramDrawingReader')
    DmlDiagramLayoutReader = _lazy_import(globals(), 'DmlDiagramLayoutReader', 'aspose.words_foss.rw.dml.reader.dmldiagramlayoutreader', 'DmlDiagramLayoutReader')
    DmlDiagramStylesReader = _lazy_import(globals(), 'DmlDiagramStylesReader', 'aspose.words_foss.rw.dml.reader.dmldiagramstylesreader', 'DmlDiagramStylesReader')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class DmlDiagramReader(DmlReaderBase):
    def __init__(self, reader: DocxDocumentReaderBase) -> None:
        self.__document_reader: DocxDocumentReaderBase = reader

    @staticmethod
    def get_drawing_rel_id(dataModel: DmlDiagramDataModel) -> str:
        drawing_id = dataModel.drawing_id

        # If dataModel extension is set, DrawingRelId from this extension have to be used.
        # Try to get DrawingRelId from dataModel extension.
        # If there are no extensions, there is nothing to do here.
        if dataModel.has_extensions:
            data_model_ext = dataModel.extensions[DataModelExt]

            if data_model_ext is not None:
                drawing_id = data_model_ext.drawing_rel_id

        return drawing_id

    @staticmethod
    def read(reader: DocxDocumentReaderBase) -> Shape:
        xml_reader = reader.xml_reader
        if xml_reader.local_name != "relIds":
            return None

        diagram_reader = DmlDiagramReader(reader)

        # Read id of the chart part and get it.
        diagram = Shape(reader.document, ShapeMarkupLanguage.Dml)
        reader.add_and_push_container(diagram)
        diagram_dml = DmlDiagram()
        diagram.dml_node = diagram_dml
        while xml_reader.move_to_next_attribute():
            local_name = xml_reader.local_name
            if local_name == "cs":
                diagram_dml.color_transform_definition = diagram_reader.read_colors(xml_reader.value)
            elif local_name == "dm":
                diagram_dml.data = diagram_reader.read_data_model(xml_reader.value)
            elif local_name == "lo":
                diagram_dml.layout = diagram_reader.read_layout(xml_reader.value)
            elif local_name == "qs":
                diagram_dml.style_definition = diagram_reader.read_styles(xml_reader.value)
            else:
                DmlReaderBase.warn_unexpected(xml_reader)

        if diagram_dml.data.drawing is not None:
            diagram_dml.data.drawing.set_parent(diagram)

        reader.pop_container(NodeType.Shape)

        return diagram

    def read_colors(self, dataPartId: str) -> DmlDiagramColorTransform:
        self.__document_reader.switch_to_part_reader_by_rel_id(dataPartId)
        color_transform = DmlDiagramColorTransformReader.read(
            self.__document_reader, self.__document_reader.compliance_info)
        self.__document_reader.restore_part_reader()

        return color_transform

    def read_data_model(self, dataPartId: str) -> DmlDiagramDataModel:
        self.__document_reader.switch_to_part_reader_by_rel_id(dataPartId)
        data_model = DmlDiagramDataReader.read(self.__document_reader)
        self.__document_reader.restore_part_reader()

        data_model.drawing = self.read_diagram_drawing(
            DmlDiagramReader.get_drawing_rel_id(data_model))

        return data_model

    def read_diagram_drawing(self, drawingRelId: str) -> ShapeBase:
        if not stringutil.has_chars(drawingRelId):
            return None

        # WORDSNET-6787 Skip reading drawing part if there is no rel target for it.
        rel_target = self.__document_reader.get_relationship_target(drawingRelId)
        if not stringutil.has_chars(rel_target) or self.__document_reader.is_external_package(drawingRelId):
            return None

        drawing = self.read_diagram_drawing_content(drawingRelId)

        # We immediately remove diagram drawing from parent drawingML, because it should not be present in the model.
        # This is simply last time successfully rendered diagram cache, we must use it for rendering only.
        if drawing is not None:
            drawing.remove()

        return drawing

    def read_diagram_drawing_content(self, drawingRelId: str) -> ShapeBase:
        drawing = None
        e_msg_pref = "Detail message"
        e_msg = "Can not parse content some of diagram drawing object from specified path. {0}: {1}"

        try:
            self.__document_reader.switch_to_part_reader_by_rel_id(drawingRelId)
            # "drawingReader" does not need check for null, when package part can not be found
            # "InvalidOperationException" will throw. Package part always has content data stream of the part.
            drawing = DmlDiagramDrawingReader.read(self.__document_reader)
        except XmlException as ex:
            # WORDSNET-13443 Skip any errors which occur while parsing diagram drawing object.
            msg = e_msg.format(e_msg_pref, ex.message)
            self.__document_reader.warn(WarningType.MinorFormattingLoss, WarningSource.DrawingML, msg)

        self.__document_reader.restore_part_reader()
        return drawing

    def read_layout(self, dataPartId: str) -> DmlDiagramLayout:
        self.__document_reader.switch_to_part_reader_by_rel_id(dataPartId)
        layout = DmlDiagramLayoutReader.read(self.__document_reader, dataPartId)
        self.__document_reader.restore_part_reader()

        return layout

    def read_styles(self, dataPartId: str) -> DmlDiagramStyleDefinition:
        self.__document_reader.switch_to_part_reader_by_rel_id(dataPartId)
        style_definition = DmlDiagramStylesReader.read(
            self.__document_reader, self.__document_reader.compliance_info)
        self.__document_reader.restore_part_reader()

        return style_definition