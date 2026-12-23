from __future__ import annotations


from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.words_foss.rw.dml.reader.dmlfillreader import DmlFillReader
from aspose.words_foss.rw.dml.reader.dmloutlinereader import DmlOutlineReader
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from aspose.words_foss.rw.dml.reader.dmlscene3dreader import DmlScene3DReader
from aspose.words_foss.rw.dml.reader.dmlshapeeffectreader import DmlShapeEffectReader
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprbase import DmlCnvPrBase
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprconnectorshape import DmlCnvPrConnectorShape
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprcontentpart import DmlCnvPrContentPart
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprgraphicframe import DmlCnvPrGraphicFrame
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprgroupshape import DmlCnvPrGroupShape
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprpicture import DmlCnvPrPicture
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprshape import DmlCnvPrShape
    from aspose.words_foss.model.drawing.core.dml.dmlcompositenode import DmlCompositeNode
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlconnection import DmlConnection
    from aspose.words_foss.model.drawing.core.dml.dmlenum import dml_to_bw_mode
    from aspose.words_foss.model.drawing.core.dml.readers.dmlgeometryreader import DmlGeometryReader
    from aspose.words_foss.rw.dml.reader.dmlhlinkreader import DmlHlinkReader
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmllock import DmlLock
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmllocks import DmlLocks
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvdrawingproperties import DmlNvDrawingProperties
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvholder import DmlNvHolder
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvprbase import DmlNvPrBase
    from aspose.words_foss.rw.dml.reader.dmltransformreader import DmlTransformReader
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.drawing.core.dml.idmlshapeprsource import IDmlShapePrSource
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    DmlCnvPrConnectorShape = _lazy_import(globals(), 'DmlCnvPrConnectorShape', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprconnectorshape', 'DmlCnvPrConnectorShape')
    DmlCnvPrContentPart = _lazy_import(globals(), 'DmlCnvPrContentPart', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprcontentpart', 'DmlCnvPrContentPart')
    DmlCnvPrGraphicFrame = _lazy_import(globals(), 'DmlCnvPrGraphicFrame', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprgraphicframe', 'DmlCnvPrGraphicFrame')
    DmlCnvPrGroupShape = _lazy_import(globals(), 'DmlCnvPrGroupShape', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprgroupshape', 'DmlCnvPrGroupShape')
    DmlCnvPrPicture = _lazy_import(globals(), 'DmlCnvPrPicture', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprpicture', 'DmlCnvPrPicture')
    DmlCnvPrShape = _lazy_import(globals(), 'DmlCnvPrShape', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprshape', 'DmlCnvPrShape')
    DmlConnection = _lazy_import(globals(), 'DmlConnection', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlconnection', 'DmlConnection')
    dml_to_bw_mode = _lazy_import(globals(), 'dml_to_bw_mode', 'aspose.words_foss.model.drawing.core.dml.dmlenum', 'dml_to_bw_mode')
    DmlGeometryReader = _lazy_import(globals(), 'DmlGeometryReader', 'aspose.words_foss.model.drawing.core.dml.readers.dmlgeometryreader', 'DmlGeometryReader')
    DmlHlinkReader = _lazy_import(globals(), 'DmlHlinkReader', 'aspose.words_foss.rw.dml.reader.dmlhlinkreader', 'DmlHlinkReader')
    DmlLock = _lazy_import(globals(), 'DmlLock', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmllock', 'DmlLock')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    DmlNvDrawingProperties = _lazy_import(globals(), 'DmlNvDrawingProperties', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvdrawingproperties', 'DmlNvDrawingProperties')
    DmlNvHolder = _lazy_import(globals(), 'DmlNvHolder', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvholder', 'DmlNvHolder')
    DmlTransformReader = _lazy_import(globals(), 'DmlTransformReader', 'aspose.words_foss.rw.dml.reader.dmltransformreader', 'DmlTransformReader')


class DmlNodePropertiesReader(DmlReaderBase):
    def __init__(self) -> None:
        pass

    @staticmethod
    def create_connector_properties(tagName: str) -> DmlCnvPrBase:
        if tagName == "cNvCxnSpPr" or tagName == "cNvCnPr":
            # This connector shape properties in ISO 29500.
            return DmlCnvPrConnectorShape()
        if tagName == "cNvFrPr" or tagName == "cNvGraphicFramePr":
            return DmlCnvPrGraphicFrame()
        if tagName == "cNvGrpSpPr":
            return DmlCnvPrGroupShape()
        if tagName == "cNvPicPr":
            return DmlCnvPrPicture()
        if tagName == "cNvSpPr":
            return DmlCnvPrShape()
        if tagName == "cNvContentPartPr":
            return DmlCnvPrContentPart()
        raise ArgumentException("Unexpected connector properties type.")

    @staticmethod
    def read_connection(reader: NrxXmlReader) -> DmlConnection:
        connection = DmlConnection()

        # WORDSNET-23908 Identifiers of shape connectors have "unsignedInt" type.
        connection.id = reader.read_u_int_attribute("id", 0)
        connection.index = reader.read_u_int_attribute("idx", 0)

        reader.move_to_element()
        reader.ignore_element_no_warn()
        return connection

    @staticmethod
    def read_locks(locks: DmlLocks, reader: NrxXmlReader) -> None:
        lock_by_attribute = {
            "noAdjustHandles": DmlLock.NoAdjustHandles,
            "noChangeArrowheads": DmlLock.NoChangeArrowheads,
            "noChangeAspect": DmlLock.NoChangeAspect,
            "noChangeShapeType": DmlLock.NoChangeShapeType,
            "noEditPoints": DmlLock.NoEditPoints,
            "noGrp": DmlLock.NoGroup,
            "noUngrp": DmlLock.NoUngroup,
            "noMove": DmlLock.NoMove,
            "noResize": DmlLock.NoResize,
            "noRot": DmlLock.NoRotation,
            "noSelect": DmlLock.NoSelect,
            "noCrop": DmlLock.NoCrop,
            "noTextEdit": DmlLock.NoTextEdit,
            "noDrilldown": DmlLock.NoDrilldown,
        }
        while reader.move_to_next_attribute():
            lock = lock_by_attribute.get(reader.local_name)
            if lock is not None:
                locks.add_lock(lock, reader.value_as_bool)
            else:
                DmlReaderBase.warn_unexpected(reader)

    @staticmethod
    def read_non_visual_connector_properties(docReader: DocxDocumentReaderBase) -> DmlCnvPrBase:
        reader = docReader.xml_reader
        pr = DmlNodePropertiesReader.create_connector_properties(reader.local_name)

        # Read attributes.
        if pr.holder == DmlNvHolder.Shape:
            pr.text_box = reader.read_bool_attribute("txBox", False)

        if pr.holder == DmlNvHolder.Picture:
            pr.prefer_relative_resize = reader.read_bool_attribute("preferRelativeResize", True)

        if pr.holder == DmlNvHolder.ContentPart:
            pr.is_comment = reader.read_bool_attribute("isComment", True)

        reader.move_to_element()

        tagName = reader.local_name
        while reader.read_child(tagName):
            name = reader.local_name
            if name == "extLst":
                pr.extensions = DmlExtensionListReader.read(docReader)
            elif name in ("cxnSpLocks", "graphicFrameLocks", "grpSpLocks",
                          "picLocks", "spLocks", "cpLocks"):
                DmlNodePropertiesReader.read_shape_locks(pr.locks, docReader)
            elif name == "stCxn":
                pr.connection_start = DmlNodePropertiesReader.read_connection(reader)
            elif name == "endCxn":
                pr.connection_end = DmlNodePropertiesReader.read_connection(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(reader)

        return pr

    @staticmethod
    def read_non_visual_drawing_properties(reader: DocxDocumentReaderBase) -> DmlNvDrawingProperties:
        nvPr = DmlNvDrawingProperties()

        xmlReader = reader.xml_reader
        # Read attributes.
        nvPr.description = xmlReader.read_attribute("descr", "")
        nvPr.name = xmlReader.read_attribute("name", "")
        nvPr.title = xmlReader.read_attribute("title", "")
        nvPr.hidden = xmlReader.read_bool_attribute("hidden", False)
        nvPr.id = xmlReader.read_int_attribute("id", 0)

        while xmlReader.read_child("cNvPr"):
            name = xmlReader.local_name
            if name == "hlinkClick":
                nvPr.hlink_click = DmlHlinkReader.read(reader)
            elif name == "extLst":
                nvPr.extensions = DmlExtensionListReader.read(reader)
            elif name == "hlinkHover":
                DmlReaderBase.warn_not_supported_and_ignore_element(xmlReader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xmlReader)

        return nvPr

    @staticmethod
    def read_non_visual_properties(nvPr: DmlNvPrBase, reader: DocxDocumentReaderBase) -> None:
        xmlReader = reader.xml_reader
        tagName = xmlReader.local_name
        while xmlReader.read_child(tagName):
            name = xmlReader.local_name
            if name in ("cNvCxnSpPr", "cNvGraphicFramePr", "cNvGrpSpPr",
                        "cNvPicPr", "cNvSpPr", "cNvContentPartPr"):
                nvPr.c_nv_properties = DmlNodePropertiesReader.read_non_visual_connector_properties(reader)
            elif name == "cNvPr":
                nvPr.nv_drawing_properties = DmlNodePropertiesReader.read_non_visual_drawing_properties(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xmlReader)

    @staticmethod
    def read_shape_locks(locks: DmlLocks, reader: DocxDocumentReaderBase) -> None:
        xmlReader = reader.xml_reader

        DmlNodePropertiesReader.read_locks(locks, xmlReader)

        xmlReader.move_to_element()

        tagName = xmlReader.local_name
        while xmlReader.read_child(tagName):
            if xmlReader.local_name == "extLst":
                locks.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xmlReader)

    @staticmethod
    def read_shape_properties(reader: DocxDocumentReaderBase, shape: IDmlShapePrSource) -> None:
        xmlReader = reader.xml_reader
        complianceInfo = reader.compliance_info
        # Read attributes.
        while xmlReader.move_to_next_attribute():
            if xmlReader.local_name == "bwMode":
                shape.bw_mode = dml_to_bw_mode(xmlReader.value)
            else:
                DmlReaderBase.warn_unexpected(xmlReader)

        while xmlReader.read_child("spPr"):
            name = xmlReader.local_name
            if name == "custGeom":
                shape.geometry = DmlGeometryReader.read(xmlReader, complianceInfo)
            elif name == "xfrm":
                shape.transform = DmlTransformReader.read_transform(xmlReader, complianceInfo)
            elif name == "prstGeom":
                shape.geometry = DmlGeometryReader.read(xmlReader, complianceInfo)
            elif name in ("blipFill", "gradFill", "grpFill", "noFill", "pattFill", "solidFill"):
                shape.fill = DmlFillReader.read(reader)
            elif name == "ln":
                shape.outline = DmlOutlineReader.read(reader)
            elif name == "effectLst":
                shape.effects = DmlShapeEffectReader.read_effects(reader, False, False)
            elif name == "effectDag":
                shape.effects = DmlShapeEffectReader.read_effects(reader, False, True)
            elif name == "scene3d":
                shape.scene_3_d_properties = DmlScene3DReader.read_scene_3_d_properties(reader, complianceInfo)
            elif name == "sp3d":
                shape.shape_3_d_properties = DmlScene3DReader.read_shape_3_d_properties(reader, complianceInfo)
            elif name == "extLst":
                shape.sp_pr_extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xmlReader)

    @staticmethod
    def read_visual_group_shape_properties(reader: DocxDocumentReaderBase, node: DmlCompositeNode) -> None:
        xmlReader = reader.xml_reader
        complianceInfo = reader.compliance_info

        if (node.dml_node_type == DmlNodeType.WordprocessingGroupShape) or \
                (node.dml_node_type == DmlNodeType.GroupShape):
            node.bw_mode = dml_to_bw_mode(xmlReader.read_attribute("bwMode", "auto"))

        while xmlReader.read_child("grpSpPr"):
            name = xmlReader.local_name
            if name == "xfrm":
                node.transform = DmlTransformReader.read_group_transform(xmlReader, complianceInfo)
            elif name in ("blipFill", "gradFill", "grpFill", "noFill", "pattFill", "solidFill"):
                node.fill = DmlFillReader.read(reader)
            elif name == "effectLst":
                node.effects = DmlShapeEffectReader.read_effects(reader, False, False)
            elif name == "effectDag":
                node.effects = DmlShapeEffectReader.read_effects(reader, False, True)
            elif name == "scene3d":
                node.scene_3_d_properties = DmlScene3DReader.read_scene_3_d_properties(reader, complianceInfo)
            elif name == "extLst":
                node.extensions = DmlExtensionListReader.read(reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(xmlReader)