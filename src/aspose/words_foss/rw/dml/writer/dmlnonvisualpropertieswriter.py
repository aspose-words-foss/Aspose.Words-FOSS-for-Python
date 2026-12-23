from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
    from aspose.words_foss.rw.dml.writer import dmlhlinkwriter
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprbase import DmlCnvPrBase
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprconnectorshape import DmlCnvPrConnectorShape
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprcontentpart import DmlCnvPrContentPart
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprgraphicframe import DmlCnvPrGraphicFrame
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprgroupshape import DmlCnvPrGroupShape
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprpicture import DmlCnvPrPicture
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprshape import DmlCnvPrShape
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlconnection import DmlConnection
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmllock import DmlLock
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmllocks import DmlLocks
    from aspose.words_foss.model.drawing.core.dml.dmlnode import DmlNode
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvdrawingproperties import DmlNvDrawingProperties
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvholder import DmlNvHolder
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from dotnet.exceptions import ArgumentException
else:
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')
    dmlhlinkwriter = _lazy_import(globals(), 'dmlhlinkwriter', 'aspose.words_foss.rw.dml.writer', 'dmlhlinkwriter')
    DmlLock = _lazy_import(globals(), 'DmlLock', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmllock', 'DmlLock')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    DmlNvHolder = _lazy_import(globals(), 'DmlNvHolder', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvholder', 'DmlNvHolder')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')


def dml_lock_to_attr_name(dmlLock: DmlLock) -> str:
    if dmlLock == DmlLock.NoGroup:
        return "noGrp"
    if dmlLock == DmlLock.NoSelect:
        return "noSelect"
    if dmlLock == DmlLock.NoRotation:
        return "noRot"
    if dmlLock == DmlLock.NoChangeAspect:
        return "noChangeAspect"
    if dmlLock == DmlLock.NoMove:
        return "noMove"
    if dmlLock == DmlLock.NoResize:
        return "noResize"
    if dmlLock == DmlLock.NoEditPoints:
        return "noEditPoints"
    if dmlLock == DmlLock.NoAdjustHandles:
        return "noAdjustHandles"
    if dmlLock == DmlLock.NoChangeArrowheads:
        return "noChangeArrowheads"
    if dmlLock == DmlLock.NoChangeShapeType:
        return "noChangeShapeType"
    if dmlLock == DmlLock.NoDrilldown:
        return "noDrilldown"
    if dmlLock == DmlLock.NoUngroup:
        return "noUngrp"
    if dmlLock == DmlLock.NoCrop:
        return "noCrop"
    if dmlLock == DmlLock.NoTextEdit:
        return "noTextEdit"
    raise ArgumentException("Unexpected lock type.")


def get_locks_tag_name(holder: DmlNvHolder) -> str:
    if holder == DmlNvHolder.ConnectionShape:
        return "cxnSpLocks"
    if holder == DmlNvHolder.GraphicFrame:
        return "graphicFrameLocks"
    if holder == DmlNvHolder.GroupShape:
        return "grpSpLocks"
    if holder == DmlNvHolder.Picture:
        return "picLocks"
    if holder == DmlNvHolder.Shape:
        return "spLocks"
    if holder == DmlNvHolder.ContentPart:
        return "cpLocks"
    raise ArgumentException("Unexpected non-visual properties holder.")


def get_nv_pr_tag_name(holder: DmlNvHolder) -> str:
    if holder == DmlNvHolder.ConnectionShape:
        return "nvCxnSpPr"
    if holder == DmlNvHolder.GraphicFrame:
        return "nvGraphicFramePr"
    if holder == DmlNvHolder.GroupShape:
        return "nvGrpSpPr"
    if holder == DmlNvHolder.Picture:
        return "nvPicPr"
    if holder == DmlNvHolder.Shape:
        return "nvSpPr"
    if holder == DmlNvHolder.ContentPart:
        return "nvContentPartPr"
    raise ArgumentException("Unexpected non-visual properties holder.")


def write_cnv_pr_connection_shape(prefix: str, cNvPr: DmlCnvPrConnectorShape, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict

    # WORDSNET-26689 When writing the 21.3.2.15 'nvCxnSpPr' (Connector Non Visual Properties) element of the
    # http://purl.oclc.org/ooxml/drawingml/chartDrawing namespace (prefix 'cdr'), the element name is 'cNvCxnSpPr'.
    connector_tag_name = "cNvCnPr" if (is_iso_strict and prefix != "cdr") else "cNvCxnSpPr"

    tag_name = "wps:cNvCnPr" if prefix == "wps" else f"{prefix}:{connector_tag_name}"

    builder.start_element(tag_name)
    write_locks(cNvPr, writer)

    dmlextensionlistwriter.write(cNvPr.extensions, writer)

    # WORDSNET-17029 Write namespaces to preserve links between shapes.
    if cNvPr.connection_start is not None:
        write_shape_connections_attributes(builder, "a:stCxn", cNvPr.connection_start)
    if cNvPr.connection_end is not None:
        write_shape_connections_attributes(builder, "a:endCxn", cNvPr.connection_end)

    builder.end_element(tag_name)


def write_cnv_pr_content_part(prefix: str, cNvPr: DmlCnvPrContentPart, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    tag_name = f"{prefix}:cNvContentPartPr"

    builder.start_element(tag_name)
    write_locks(cNvPr, writer)
    if not cNvPr.is_comment:
        builder.write_attribute("isComment", cNvPr.is_comment)

    builder.end_element(tag_name)


def write_cnv_pr_graphic_frame(prefix: str, tag: str, cNvPr: DmlCnvPrGraphicFrame, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    tag_name = f"{prefix}:{tag}"

    builder.start_element(tag_name)
    write_locks(cNvPr, writer)
    dmlextensionlistwriter.write(cNvPr.extensions, writer)
    builder.end_element(tag_name)


def write_cnv_pr_group_shape(prefix: str, cNvPr: DmlCnvPrGroupShape, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    tag_name = f"{prefix}:cNvGrpSpPr"

    builder.start_element(tag_name)
    write_locks(cNvPr, writer)
    dmlextensionlistwriter.write(cNvPr.extensions, writer)
    builder.end_element(tag_name)


def write_cnv_pr_picture(prefix: str, cNvPr: DmlCnvPrPicture, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    tag_name = f"{prefix}:cNvPicPr"

    builder.start_element(tag_name)
    write_locks(cNvPr, writer)
    dmlextensionlistwriter.write(cNvPr.extensions, writer)
    builder.end_element(tag_name)


def write_cnv_pr_shape(prefix: str, cNvPr: DmlCnvPrShape, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    tag_name = f"{prefix}:cNvSpPr"

    builder.start_element(tag_name)
    builder.write_attribute_if_true("txBox", cNvPr.text_box)
    write_locks(cNvPr, writer)
    dmlextensionlistwriter.write(cNvPr.extensions, writer)
    builder.end_element(tag_name)


def write_connector_properties(prefix: str, writer: DocxDocumentWriterBase, node: DmlNode) -> None:
    cNvPr = node.non_visual_pr.c_nv_properties

    holder = cNvPr.holder
    if holder == DmlNvHolder.ConnectionShape:
        write_cnv_pr_connection_shape(prefix, cNvPr, writer)
    elif holder == DmlNvHolder.GraphicFrame:
        # Non visual properties "cNvFrPr" and "cNvGraphicFramePr" have the same schema definition
        # but using different tag names.
        tag = "cNvGraphicFramePr"
        if node.dml_node_type == DmlNodeType.GraphicFrame:
            tag = "cNvGraphicFramePr" if node.is_parent_locked_canvas else "cNvFrPr"

        write_cnv_pr_graphic_frame(prefix, tag, cNvPr, writer)
    elif holder == DmlNvHolder.GroupShape:
        write_cnv_pr_group_shape(prefix, cNvPr, writer)
    elif holder == DmlNvHolder.Picture:
        write_cnv_pr_picture(prefix, cNvPr, writer)
    elif holder == DmlNvHolder.Shape:
        write_cnv_pr_shape(prefix, cNvPr, writer)
    elif holder == DmlNvHolder.ContentPart:
        write_cnv_pr_content_part(prefix, cNvPr, writer)
    else:
        raise ArgumentException("Unexpected non-visual properties holder.")


def write_lock(dmlLock: DmlLock, locks: DmlLocks, builder: DocxBuilder) -> None:
    val = locks.get_lock(dmlLock)
    if val is None:
        return

    builder.write_attribute(dml_lock_to_attr_name(dmlLock), val)


def write_locks(cNvPr: DmlCnvPrBase, writer: DocxDocumentWriterBase) -> None:
    if cNvPr.locks.count == 0:
        return

    prefix = "a"

    builder = writer.current_builder

    tag_name = f"{prefix}:{get_locks_tag_name(cNvPr.holder)}"

    builder.start_element(tag_name)

    write_lock(DmlLock.NoGroup, cNvPr.locks, builder)
    write_lock(DmlLock.NoSelect, cNvPr.locks, builder)
    write_lock(DmlLock.NoRotation, cNvPr.locks, builder)
    write_lock(DmlLock.NoChangeAspect, cNvPr.locks, builder)
    write_lock(DmlLock.NoMove, cNvPr.locks, builder)
    write_lock(DmlLock.NoResize, cNvPr.locks, builder)
    write_lock(DmlLock.NoEditPoints, cNvPr.locks, builder)
    write_lock(DmlLock.NoAdjustHandles, cNvPr.locks, builder)
    write_lock(DmlLock.NoChangeArrowheads, cNvPr.locks, builder)
    write_lock(DmlLock.NoChangeShapeType, cNvPr.locks, builder)
    write_lock(DmlLock.NoDrilldown, cNvPr.locks, builder)
    write_lock(DmlLock.NoUngroup, cNvPr.locks, builder)
    write_lock(DmlLock.NoCrop, cNvPr.locks, builder)
    write_lock(DmlLock.NoTextEdit, cNvPr.locks, builder)

    dmlextensionlistwriter.write(prefix, cNvPr.locks.extensions, writer)

    builder.end_element(tag_name)


def write_non_visual_drawing_properties(prefix: str, nvPr: DmlNvDrawingProperties, writer: DocxDocumentWriterBase) -> None:
    if nvPr is None:
        return

    builder = writer.current_builder

    tag_name = f"{prefix}:cNvPr"
    builder.start_element(tag_name)

    # id and name are required attributes.
    builder.write_attribute_string("id", str(nvPr.id))
    builder.write_attribute_string("name", nvPr.name)
    builder.write_attribute("descr", nvPr.description)
    builder.write_attribute_if_true("hidden", nvPr.hidden)
    hlink_click = nvPr.hlink_click

    if hlink_click is not None:
        dmlhlinkwriter.write_hlink(
            "a:hlinkClick",
            hlink_click.id,
            hlink_click.target_frame,
            hlink_click.tooltip,
            hlink_click.extensions,
            writer,
        )

    dmlextensionlistwriter.write(nvPr.extensions, writer)
    builder.end_element(tag_name)


def write_nv_pr(prefix: str, node: DmlNode, writer: DocxDocumentWriterBase) -> None:
    if node.non_visual_pr is None:
        return

    if prefix in ("wpg", "wpc", "wps", "wp"):
        # This element MUST NOT be present when the Wordprocessing Shape,
        # Canvas or Group is contained directly by a graphicData.
        # Check this by checking parent.
        if node.parent is not None and node.parent.node_type == NodeType.GroupShape:
            write_non_visual_drawing_properties(prefix, node.non_visual_pr.nv_drawing_properties, writer)

        write_connector_properties(prefix, writer, node)
        return

    tag_name = f"{prefix}:{get_nv_pr_tag_name(node.non_visual_pr.holder)}"

    builder = writer.current_builder

    builder.start_element(tag_name)

    # This is strange behavior of MS Word. According to the spec 'cNvPr' is required,
    # but MS Word treat document with 'cNvPr' inside 'nvContentPartPr' as invalid and does not open it.
    # So simply do not write it for now.
    if node.non_visual_pr.holder != DmlNvHolder.ContentPart:
        write_non_visual_drawing_properties(prefix, node.non_visual_pr.nv_drawing_properties, writer)
    write_connector_properties(prefix, writer, node)
    builder.end_element(tag_name)


def write_shape_connections_attributes(builder: DocxBuilder, elementName: str, connection: DmlConnection) -> None:
    # WriteElementWithAttributes can not be used due to limitations related with "uint" while writing the attribute values.
    builder.start_element(elementName)

    builder.write_attribute_u_int("id", connection.id)
    builder.write_attribute_u_int("idx", connection.index)

    builder.end_element(elementName)