from __future__ import annotations
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.writer import dmlnamespaceutil
    from aspose.words_foss.rw.dml.writer import dmlnonvisualpropertieswriter
    from aspose.words_foss.rw.dml.writer import dmlshapepropertieswriter
    from aspose.words_foss.rw.dml.writer import dmlshapestylewriter
    from aspose.words_foss.rw.dml.writer import dmltextshapewriter
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
else:
    dmlnamespaceutil = _lazy_import(globals(), 'dmlnamespaceutil', 'aspose.words_foss.rw.dml.writer', 'dmlnamespaceutil')
    dmlnonvisualpropertieswriter = _lazy_import(globals(), 'dmlnonvisualpropertieswriter', 'aspose.words_foss.rw.dml.writer', 'dmlnonvisualpropertieswriter')
    dmlshapepropertieswriter = _lazy_import(globals(), 'dmlshapepropertieswriter', 'aspose.words_foss.rw.dml.writer', 'dmlshapepropertieswriter')
    dmlshapestylewriter = _lazy_import(globals(), 'dmlshapestylewriter', 'aspose.words_foss.rw.dml.writer', 'dmlshapestylewriter')
    dmltextshapewriter = _lazy_import(globals(), 'dmltextshapewriter', 'aspose.words_foss.rw.dml.writer', 'dmltextshapewriter')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')


def write_end(dml: ShapeBase, writer: DocxDocumentWriterBase) -> None:
    currentBuilder = writer.current_builder
    isIsoStrict = writer.compliance == OoxmlComplianceCore.IsoStrict

    if dml.has_child_nodes:
        currentBuilder.end_element("wne:txbxContent" if isIsoStrict else "w:txbxContent")
        currentBuilder.end_element("wp:txbx" if isIsoStrict else "wps:txbx")

    if dml.dml_node.dml_node_type == DmlNodeType.WordprocessingShape:
        dmltextshapewriter.write(dml.dml_node, writer)

    currentBuilder.end_element()  # Closes either "a:sp" or "wps:wsp".


def write_start(dml: ShapeBase, writer: DocxDocumentWriterBase) -> None:
    dmlNode = dml.dml_node

    if (dmlNode.dml_node_type != DmlNodeType.Shape
            and dmlNode.dml_node_type != DmlNodeType.WordprocessingShape
            and dmlNode.dml_node_type != DmlNodeType.ConnectorShape):
        raise ArgumentException("Unexpected Dml node type.")

    dmlShape = dmlNode  # (DmlShape)dmlNode: the node is a DmlShape here
    isIsoStrict = writer.compliance == OoxmlComplianceCore.IsoStrict

    if dmlShape.dml_node_type == DmlNodeType.Shape:
        prefix = "a"
        rootTagName = "a:sp"
    elif dmlShape.dml_node_type == DmlNodeType.WordprocessingShape:
        prefix = "wp" if isIsoStrict else "wps"
        rootTagName = f"{prefix}:wsp"
    elif dmlShape.dml_node_type == DmlNodeType.ConnectorShape:
        prefix = "a"
        rootTagName = "a:cxnSp"
    else:
        raise ArgumentException("Unexpected Dml node type.")

    builder = writer.current_builder

    builder.start_element(rootTagName)

    if dmlShape.dml_node_type == DmlNodeType.WordprocessingShape and not isIsoStrict:
        builder.write_attribute(
            "xmlns:wps",
            dmlnamespaceutil.get_namespace(DmlNodeType.WordprocessingShape, False),
        )

    dmlnonvisualpropertieswriter.write_nv_pr(prefix, dmlShape, writer)
    dmlshapepropertieswriter.write(dmlShape, writer)
    if dml.dml_node.dml_node_type == DmlNodeType.Shape:
        dmltextshapewriter.write(dml.dml_node, writer)

    dmlshapestylewriter.write(dmlShape, writer)

    if dml.has_child_nodes:
        tagName = "wp:txbx" if isIsoStrict else "wps:txbx"
        builder.start_element(tagName)
        builder.write_attribute_if_not_zero("id", dml.textbox_id)

        tagName = "wne:txbxContent" if isIsoStrict else "w:txbxContent"
        builder.start_element(tagName)
    elif dml.linked_textbox_id > 0:
        tagName = "wp:linkedTxbx" if isIsoStrict else "wps:linkedTxbx"
        builder.start_element(tagName)
        builder.write_attribute_if_not_zero("id", dml.linked_textbox_id)
        builder.write_attribute_if_not_zero("seq", dml.linked_textbox_seq)
        builder.end_element(tagName)