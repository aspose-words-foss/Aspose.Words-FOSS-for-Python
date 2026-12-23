from __future__ import annotations
from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.writer import dmlcanvaswriter
    from aspose.words_foss.rw.dml.writer import dmlchartwriter
    from aspose.words_foss.rw.dml.writer import dmlcontentpartwriter
    from aspose.words_foss.rw.dml.writer import dmldiagramwriter
    from aspose.words_foss.rw.dml.writer import dmlgraphicframewriter
    from aspose.words_foss.rw.dml.writer import dmlgroupshapewriter
    from aspose.words_foss.rw.dml.writer import dmlnamespaceutil
    from aspose.words_foss.rw.dml.writer import dmlpicturewriter
    from aspose.words_foss.rw.dml.writer import dmlshapewriter
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
else:
    dmlcanvaswriter = _lazy_import(globals(), 'dmlcanvaswriter', 'aspose.words_foss.rw.dml.writer', 'dmlcanvaswriter')
    dmlchartwriter = _lazy_import(globals(), 'dmlchartwriter', 'aspose.words_foss.rw.dml.writer', 'dmlchartwriter')
    dmlcontentpartwriter = _lazy_import(globals(), 'dmlcontentpartwriter', 'aspose.words_foss.rw.dml.writer', 'dmlcontentpartwriter')
    dmldiagramwriter = _lazy_import(globals(), 'dmldiagramwriter', 'aspose.words_foss.rw.dml.writer', 'dmldiagramwriter')
    dmlgraphicframewriter = _lazy_import(globals(), 'dmlgraphicframewriter', 'aspose.words_foss.rw.dml.writer', 'dmlgraphicframewriter')
    dmlgroupshapewriter = _lazy_import(globals(), 'dmlgroupshapewriter', 'aspose.words_foss.rw.dml.writer', 'dmlgroupshapewriter')
    dmlnamespaceutil = _lazy_import(globals(), 'dmlnamespaceutil', 'aspose.words_foss.rw.dml.writer', 'dmlnamespaceutil')
    dmlpicturewriter = _lazy_import(globals(), 'dmlpicturewriter', 'aspose.words_foss.rw.dml.writer', 'dmlpicturewriter')
    dmlshapewriter = _lazy_import(globals(), 'dmlshapewriter', 'aspose.words_foss.rw.dml.writer', 'dmlshapewriter')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')


def is_graphic_wrapped_shape(dml: ShapeBase) -> bool:

    if dml.is_top_level:
        return True

    # Shape has to be wrapped into "graphicData" element when it is a child item of the graphic frame.
    parent = dml.parent_node
    return (parent.node_type == NodeType.GroupShape
            and parent.dml_node is not None
            and parent.dml_node.dml_node_type == DmlNodeType.GraphicFrame)


def write_dml_node_end(dml: ShapeBase, writer: DocxDocumentWriterBase) -> None:
    node_type = dml.dml_node.dml_node_type
    if node_type in (DmlNodeType.LockedCanvas, DmlNodeType.WordprocessingCanvas):
        dmlcanvaswriter.write_end(writer)
    elif node_type in (DmlNodeType.Picture,
                       DmlNodeType.Chart,
                       DmlNodeType.ChartEx,
                       DmlNodeType.Diagram,
                       DmlNodeType.ContentPart):
        # Do nothing because whole objects are written using corresponding Write method.
        pass
    elif node_type in (DmlNodeType.WordprocessingShape,
                       DmlNodeType.Shape,
                       DmlNodeType.ConnectorShape):
        dmlshapewriter.write_end(dml, writer)
    elif node_type in (DmlNodeType.WordprocessingGroupShape, DmlNodeType.GroupShape):
        dmlgroupshapewriter.write_end(writer)
    elif node_type == DmlNodeType.GraphicFrame:
        dmlgraphicframewriter.write_end(writer, dml)
    else:
        raise ArgumentException("Unexpected DrawingML type.")


def write_dml_node_start(dml: ShapeBase, writer: DocxDocumentWriterBase) -> None:
    node_type = dml.dml_node.dml_node_type
    if node_type in (DmlNodeType.LockedCanvas, DmlNodeType.WordprocessingCanvas):
        dmlcanvaswriter.write_start(dml, writer)
    elif node_type == DmlNodeType.Picture:
        dmlpicturewriter.write(dml, writer)
    elif node_type in (DmlNodeType.Chart, DmlNodeType.ChartEx):
        dmlchartwriter.write(dml, writer)
    elif node_type == DmlNodeType.Diagram:
        dmldiagramwriter.write(dml.dml_node, writer)
    elif node_type in (DmlNodeType.WordprocessingShape,
                       DmlNodeType.Shape,
                       DmlNodeType.ConnectorShape):
        dmlshapewriter.write_start(dml, writer)
    elif node_type in (DmlNodeType.WordprocessingGroupShape, DmlNodeType.GroupShape):
        dmlgroupshapewriter.write_start(dml, writer)
    elif node_type == DmlNodeType.ContentPart:
        dmlcontentpartwriter.write(dml, writer)
    elif node_type == DmlNodeType.GraphicFrame:
        # According to spec can occur in group shape or canvas.
        dmlgraphicframewriter.write_start(dml, writer)
    else:
        raise ArgumentException("Unexpected DrawingML type.")


def write_end(dml: ShapeBase, writer: DocxDocumentWriterBase) -> None:
    write_dml_node_end(dml, writer)

    if is_graphic_wrapped_shape(dml):
        writer.current_builder.end_element("a:graphicData")
        writer.current_builder.end_element("a:graphic")


def write_start(dml: ShapeBase, writer: DocxDocumentWriterBase) -> None:
    if is_graphic_wrapped_shape(dml):
        builder = writer.current_builder
        is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict

        builder.start_element("a:graphic")
        builder.write_attribute(
            "xmlns:a",
            DocxNamespaces.get_namespace(DocxNamespace.DrawingMLMain, is_iso_strict))

        builder.start_element("a:graphicData")
        builder.write_attribute(
            "uri",
            dmlnamespaceutil.get_namespace(dml.dml_node.dml_node_type, is_iso_strict))

    write_dml_node_start(dml, writer)