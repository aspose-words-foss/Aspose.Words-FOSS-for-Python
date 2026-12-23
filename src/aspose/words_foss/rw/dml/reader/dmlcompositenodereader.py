from __future__ import annotations
from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.rw.dml.reader.dmlfillreader import DmlFillReader
from aspose.words_foss.rw.dml.reader.dmloutlinereader import DmlOutlineReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.reader.dmlcontentpartreader import DmlContentPartReader
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.dmlgroupshape import DmlGroupShape
    from aspose.words_foss.model.drawing.core.dml.dmllockedcanvas import DmlLockedCanvas
    from aspose.words_foss.model.drawing.core.dml.dmlnode import DmlNode
    from aspose.words_foss.rw.dml.reader.dmlnodepropertiesreader import DmlNodePropertiesReader
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvprgraphicframe import DmlNvPrGraphicFrame
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvprgroupshape import DmlNvPrGroupShape
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.rw.dml.reader.dmlpicturereader import DmlPictureReader
    from aspose.words_foss.rw.dml.reader.dmlshapereader import DmlShapeReader
    from aspose.words_foss.rw.dml.reader.dmltextshapereader import DmlTextShapeReader
    from aspose.words_foss.rw.dml.reader.dmltransformreader import DmlTransformReader
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.drawing.groupshape import GroupShape
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
else:
    DmlContentPartReader = _lazy_import(globals(), 'DmlContentPartReader', 'aspose.words_foss.rw.dml.reader.dmlcontentpartreader', 'DmlContentPartReader')
    DmlGroupShape = _lazy_import(globals(), 'DmlGroupShape', 'aspose.words_foss.model.drawing.core.dml.dmlgroupshape', 'DmlGroupShape')
    DmlLockedCanvas = _lazy_import(globals(), 'DmlLockedCanvas', 'aspose.words_foss.model.drawing.core.dml.dmllockedcanvas', 'DmlLockedCanvas')
    DmlNodePropertiesReader = _lazy_import(globals(), 'DmlNodePropertiesReader', 'aspose.words_foss.rw.dml.reader.dmlnodepropertiesreader', 'DmlNodePropertiesReader')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    DmlNvPrGraphicFrame = _lazy_import(globals(), 'DmlNvPrGraphicFrame', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvprgraphicframe', 'DmlNvPrGraphicFrame')
    DmlNvPrGroupShape = _lazy_import(globals(), 'DmlNvPrGroupShape', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvprgroupshape', 'DmlNvPrGroupShape')
    DmlPictureReader = _lazy_import(globals(), 'DmlPictureReader', 'aspose.words_foss.rw.dml.reader.dmlpicturereader', 'DmlPictureReader')
    DmlShapeReader = _lazy_import(globals(), 'DmlShapeReader', 'aspose.words_foss.rw.dml.reader.dmlshapereader', 'DmlShapeReader')
    DmlTextShapeReader = _lazy_import(globals(), 'DmlTextShapeReader', 'aspose.words_foss.rw.dml.reader.dmltextshapereader', 'DmlTextShapeReader')
    DmlTransformReader = _lazy_import(globals(), 'DmlTransformReader', 'aspose.words_foss.rw.dml.reader.dmltransformreader', 'DmlTransformReader')
    GroupShape = _lazy_import(globals(), 'GroupShape', 'aspose.words_foss.model.drawing.groupshape', 'GroupShape')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')


class DmlCompositeNodeReader(DmlReaderBase):
    def __init__(self, reader: DocxDocumentReaderBase) -> None:
        super().__init__()
        self.__document_reader: DocxDocumentReaderBase = reader

    @staticmethod
    def check_non_visual_properties(dml: DmlNode) -> None:
        is_graphic_frame = dml.dml_node_type == DmlNodeType.GraphicFrame
        if dml.non_visual_pr is None:
            dml.non_visual_pr = DmlNvPrGraphicFrame() if is_graphic_frame else DmlNvPrGroupShape()

    def read_canvas_background(self) -> DmlFill:
        fill = None
        while self.xml_reader.read_child("bg"):
            local_name = self.xml_reader.local_name
            if local_name in ("blipFill", "gradFill", "grpFill", "noFill", "pattFill", "solidFill"):
                fill = DmlFillReader.read(self.__document_reader)
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)
        return fill

    def read_canvas_outline(self) -> DmlOutline:
        outline = None
        while self.xml_reader.read_child("whole"):
            if self.xml_reader.local_name == "ln":
                outline = DmlOutlineReader.read(self.__document_reader)
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)
        return outline

    def read_composite_node(self, dml: GroupShape) -> None:
        tag_name = self.xml_reader.local_name
        dml_node_type = dml.dml_node.dml_node_type

        while self.xml_reader.read_child(tag_name):
            local_name = self.xml_reader.local_name
            if local_name == "grpSpPr":
                DmlNodePropertiesReader.read_visual_group_shape_properties(self.__document_reader, dml.dml_node)
            elif local_name in ("sp", "cxnSp", "wsp"):
                child_dml = DmlShapeReader.read(self.__document_reader)
                self.__document_reader.add_to_dml_textboxes_map(child_dml)
            elif local_name in ("grpSp", "wgp"):
                DmlCompositeNodeReader.read_group(self.__document_reader)
            elif local_name == "pic":
                DmlPictureReader.read(self.__document_reader)
            elif local_name == "txSp":
                if isinstance(dml.dml_node, DmlGroupShape):
                    dml.dml_node.text_shape = DmlTextShapeReader.read(self.__document_reader)
                else:
                    self.warn_unexpected_and_ignore_element(self.xml_reader)
            elif local_name == "nvGrpSpPr":
                if dml.dml_node.non_visual_pr is None:
                    dml.dml_node.non_visual_pr = DmlNvPrGroupShape()
                DmlNodePropertiesReader.read_non_visual_properties(dml.dml_node.non_visual_pr, self.__document_reader)
            elif local_name == "cNvPr":
                self.read_non_visual_canvas_properties(dml.dml_node)
            elif local_name in ("cNvFrPr", "cNvGrpSpPr"):
                self.read_non_visual_drawing_properties(dml.dml_node)
            elif local_name == "bg":
                if dml_node_type == DmlNodeType.WordprocessingCanvas:
                    dml.dml_node.fill = self.read_canvas_background()
                else:
                    self.warn_unexpected_and_ignore_element(self.xml_reader)
            elif local_name == "whole":
                if dml_node_type == DmlNodeType.WordprocessingCanvas:
                    dml.dml_node.outline = self.read_canvas_outline()
                else:
                    self.warn_unexpected_and_ignore_element(self.xml_reader)
            elif local_name == "graphicFrame":
                DmlCompositeNodeReader.read_group_shape(self.__document_reader, self.xml_reader.local_name)
            elif local_name == "contentPart":
                DmlContentPartReader.read(self.__document_reader)
            elif local_name == "xfrm":
                if dml_node_type == DmlNodeType.GraphicFrame:
                    dml.dml_node.transform = DmlTransformReader.read_transform(
                        self.xml_reader, self.__document_reader.compliance_info)
                else:
                    self.warn_unexpected_and_ignore_element(self.xml_reader)
            elif local_name == "graphic":
                if dml_node_type == DmlNodeType.GraphicFrame:
                    from aspose.words_foss.rw.dml.reader.dmlgraphicsreader import DmlGraphicsReader
                    DmlGraphicsReader.read(self.__document_reader)
                else:
                    self.warn_unexpected_and_ignore_element(self.xml_reader)
            elif local_name == "extLst":
                if dml_node_type == DmlNodeType.GraphicFrame:
                    dml.dml_node.extensions = DmlExtensionListReader.read(self.__document_reader)
                else:
                    self.warn_unexpected_and_ignore_element(self.xml_reader)
            elif local_name == "nvGraphicFramePr":
                dml.dml_node.non_visual_pr = DmlNvPrGraphicFrame()
                DmlNodePropertiesReader.read_non_visual_properties(dml.dml_node.non_visual_pr, self.__document_reader)
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)

    @staticmethod
    def read_group(reader: DocxDocumentReaderBase) -> GroupShape:
        tag_name = reader.xml_reader.local_name
        if tag_name not in ("grpSp", "wgp", "spTree"):
            return None

        dml = DmlCompositeNodeReader.read_group_shape(reader, tag_name)

        # Set IsDrawingExtensions because there is ISO 29500 extension Wordprocessing group shape.
        if dml.dml_node.dml_node_type == DmlNodeType.WordprocessingGroupShape:
            reader.compliance_info.is_drawing_extensions = True

        return dml

    @staticmethod
    def read_group_shape(reader: DocxDocumentReaderBase, tagName: str) -> GroupShape:
        dml = GroupShape(reader.document, ShapeMarkupLanguage.Dml)

        dml_type = DmlReaderBase.get_shape_type(tagName)
        is_canvas = (dml_type == DmlNodeType.WordprocessingCanvas) or (dml_type == DmlNodeType.LockedCanvas)

        reader.add_and_push_container(dml)
        dml.dml_node = DmlLockedCanvas(dml_type) if is_canvas else DmlGroupShape(dml_type)
        composite_node_reader = DmlCompositeNodeReader(reader)
        composite_node_reader.read_composite_node(dml)
        reader.pop_container(NodeType.GroupShape)

        return dml

    @staticmethod
    def read_locked_canvas(reader: DocxDocumentReaderBase) -> GroupShape:
        tag_name = reader.xml_reader.local_name
        if tag_name not in ("lockedCanvas", "wpc"):
            return None

        return DmlCompositeNodeReader.read_group_shape(reader, tag_name)

    def read_non_visual_canvas_properties(self, dml: DmlNode) -> None:

        DmlCompositeNodeReader.check_non_visual_properties(dml)
        dml.non_visual_pr.nv_drawing_properties = DmlNodePropertiesReader.read_non_visual_drawing_properties(
            self.__document_reader)

    def read_non_visual_drawing_properties(self, dml: DmlNode) -> None:

        DmlCompositeNodeReader.check_non_visual_properties(dml)
        dml.non_visual_pr.c_nv_properties = DmlNodePropertiesReader.read_non_visual_connector_properties(
            self.__document_reader)

    @property
    def xml_reader(self) -> NrxXmlReader:
        return self.__document_reader.xml_reader