from __future__ import annotations

from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.rw.dml.writer import dmlfillwriter
    from aspose.words_foss.rw.dml.writer import dmlgroupshapewriter
    from aspose.words_foss.rw.dml.writer import dmlnamespaceutil
    from aspose.words_foss.rw.dml.writer import dmlnonvisualpropertieswriter
    from aspose.words_foss.rw.dml.writer import dmloutlinewriter
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype import DmlFillType
    from aspose.words_foss.model.drawing.core.dml.dmllockedcanvas import DmlLockedCanvas
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    dmlfillwriter = _lazy_import(globals(), 'dmlfillwriter', 'aspose.words_foss.rw.dml.writer', 'dmlfillwriter')
    dmlgroupshapewriter = _lazy_import(globals(), 'dmlgroupshapewriter', 'aspose.words_foss.rw.dml.writer', 'dmlgroupshapewriter')
    dmlnamespaceutil = _lazy_import(globals(), 'dmlnamespaceutil', 'aspose.words_foss.rw.dml.writer', 'dmlnamespaceutil')
    dmlnonvisualpropertieswriter = _lazy_import(globals(), 'dmlnonvisualpropertieswriter', 'aspose.words_foss.rw.dml.writer', 'dmlnonvisualpropertieswriter')
    dmloutlinewriter = _lazy_import(globals(), 'dmloutlinewriter', 'aspose.words_foss.rw.dml.writer', 'dmloutlinewriter')
    DmlFillType = _lazy_import(globals(), 'DmlFillType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype', 'DmlFillType')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')


def write_canvas_background(canvas: DmlLockedCanvas, writer: DocxDocumentWriterBase) -> None:
    if canvas.fill.dml_fill_type == DmlFillType.StyleFill:
        return

    builder = writer.builder
    tag_name = "wp:bg" if writer.compliance == OoxmlComplianceCore.IsoStrict else "wpc:bg"

    builder.start_element(tag_name)
    dmlfillwriter.write(canvas.fill, writer, False)
    builder.end_element(tag_name)


def write_canvas_outline(canvas: DmlLockedCanvas, writer: DocxDocumentWriterBase) -> None:
    if canvas.outline is None:
        return

    builder = writer.builder
    tag_name = "wp:whole" if writer.compliance == OoxmlComplianceCore.IsoStrict else "wpc:whole"

    builder.start_element(tag_name)
    dmloutlinewriter.write("a:ln", canvas.outline, writer)
    builder.end_element(tag_name)


def write_end(writer: DocxDocumentWriterBase) -> None:
    writer.builder.end_element()


def write_start(dml: ShapeBase, writer: DocxDocumentWriterBase) -> None:
    dml_node = dml.dml_node
    canvas_type = dml_node.dml_node_type
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict

    if canvas_type != DmlNodeType.LockedCanvas and canvas_type != DmlNodeType.WordprocessingCanvas:
        raise ArgumentException("Unexpected canvas shape type.")

    prefix = "wp" if is_iso_strict else "wpc"
    root_tag_name = "wp:wpc" if is_iso_strict else "wpc:wpc"

    if canvas_type == DmlNodeType.LockedCanvas:
        prefix = "a"
        root_tag_name = "lc:lockedCanvas"

    canvas = dml_node
    builder = writer.builder

    builder.start_element(root_tag_name)

    if canvas_type == DmlNodeType.LockedCanvas:
        builder.write_attribute_string(
            "xmlns:lc",
            dmlnamespaceutil.get_namespace(DmlNodeType.LockedCanvas, is_iso_strict),
        )

    if canvas_type == DmlNodeType.WordprocessingCanvas:
        write_canvas_background(canvas, writer)
        write_canvas_outline(canvas, writer)

    dmlnonvisualpropertieswriter.write_nv_pr(prefix, canvas, writer)

    if canvas_type != DmlNodeType.WordprocessingCanvas:
        dmlgroupshapewriter.write_group_shape_properties(prefix, canvas, writer)