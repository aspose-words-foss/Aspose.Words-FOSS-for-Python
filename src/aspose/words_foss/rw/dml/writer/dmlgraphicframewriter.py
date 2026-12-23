from __future__ import annotations
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.dmlnode import DmlNode
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
    from aspose.words_foss.rw.dml.writer import dmlnonvisualpropertieswriter
    from aspose.words_foss.rw.dml.writer import dmlxfrmwriter
else:
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')
    dmlnonvisualpropertieswriter = _lazy_import(globals(), 'dmlnonvisualpropertieswriter', 'aspose.words_foss.rw.dml.writer', 'dmlnonvisualpropertieswriter')
    dmlxfrmwriter = _lazy_import(globals(), 'dmlxfrmwriter', 'aspose.words_foss.rw.dml.writer', 'dmlxfrmwriter')


def get_prefix(writer: DocxDocumentWriterBase, dmlNode: DmlNode) -> str:

    is_iso_strict = (writer.compliance == OoxmlComplianceCore.IsoStrict)
    prefix = "a" if dmlNode.is_parent_locked_canvas else ("wp" if is_iso_strict else "wpg")
    return prefix


def write_end(writer: DocxDocumentWriterBase, dml: ShapeBase) -> None:

    dml_node = dml.dml_node
    group_shape = dml_node
    prefix = get_prefix(writer, dml_node)

    # See related TestJira17672 for details.
    if group_shape.is_parent_locked_canvas:
        dmlxfrmwriter.write(f"{prefix}:xfrm", group_shape.transform_internal, writer)

    # Write extensions for graphic frame.
    dmlextensionlistwriter.write(dml.dml_node.extensions, writer)
    writer.current_builder.end_element()  # Closes either "wp:graphicFrame" or "wpg:graphicFrame" or "a:graphicFrame".


def write_start(dml: ShapeBase, writer: DocxDocumentWriterBase) -> None:

    dml_node = dml.dml_node
    prefix = get_prefix(writer, dml_node)
    builder = writer.current_builder

    builder.start_element(f"{prefix}:graphicFrame")

    group_shape = dml_node
    dmlnonvisualpropertieswriter.write_nv_pr(prefix, group_shape, writer)

    if not group_shape.is_parent_locked_canvas:
        dmlxfrmwriter.write(f"{prefix}:xfrm", group_shape.transform_internal, writer)