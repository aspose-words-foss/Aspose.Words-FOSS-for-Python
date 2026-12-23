from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.xml.anyxmlbuilder import AnyXmlBuilder
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.model.drawing.core.dml.dmlshape import DmlShape
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.rw.dml import dmldiagramenum
    from aspose.words_foss.rw.dml.writer import dmlgroupshapewriter
    from aspose.words_foss.rw.dml.writer import dmlnonvisualpropertieswriter
    from aspose.words_foss.rw.dml.writer import dmlshapepropertieswriter
    from aspose.words_foss.rw.dml.writer import dmlshapestylewriter
    from aspose.words_foss.rw.dml.writer import dmltextshapewriter
    from aspose.words_foss.rw.dml.writer import dmlxfrmwriter
else:
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    dmldiagramenum = _lazy_import(globals(), 'dmldiagramenum', 'aspose.words_foss.rw.dml', 'dmldiagramenum')
    dmlgroupshapewriter = _lazy_import(globals(), 'dmlgroupshapewriter', 'aspose.words_foss.rw.dml.writer', 'dmlgroupshapewriter')
    dmlnonvisualpropertieswriter = _lazy_import(globals(), 'dmlnonvisualpropertieswriter', 'aspose.words_foss.rw.dml.writer', 'dmlnonvisualpropertieswriter')
    dmlshapepropertieswriter = _lazy_import(globals(), 'dmlshapepropertieswriter', 'aspose.words_foss.rw.dml.writer', 'dmlshapepropertieswriter')
    dmlshapestylewriter = _lazy_import(globals(), 'dmlshapestylewriter', 'aspose.words_foss.rw.dml.writer', 'dmlshapestylewriter')
    dmltextshapewriter = _lazy_import(globals(), 'dmltextshapewriter', 'aspose.words_foss.rw.dml.writer', 'dmltextshapewriter')
    dmlxfrmwriter = _lazy_import(globals(), 'dmlxfrmwriter', 'aspose.words_foss.rw.dml.writer', 'dmlxfrmwriter')


def write(drawing: ShapeBase, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder
    is_iso_strict = writer.compliance == OoxmlComplianceCore.IsoStrict

    builder.start_document("dsp:drawing")
    builder.write_attribute(
        "xmlns:dgm",
        DocxNamespaces.get_namespace(DocxNamespace.DrawingMLDiagram, is_iso_strict))
    builder.write_attribute(
        "xmlns:dsp",
        DocxNamespaces.get_namespace(DocxNamespace.DrawingMLDiagram2008, is_iso_strict))
    builder.write_attribute(
        "xmlns:a",
        DocxNamespaces.get_namespace(DocxNamespace.DrawingMLMain, is_iso_strict))

    write_group_shape("dsp:spTree", drawing, writer)

    builder.end_document()


def write_group_shape(tagName: str, group: ShapeBase, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element(tagName)

    dmlnonvisualpropertieswriter.write_nv_pr("dsp", group.dml_node, writer)
    dmlgroupshapewriter.write_group_shape_properties("dsp", group.dml_node, writer)

    for node in group.get_child_nodes(NodeType.Any, False):
        # According to the scheme only Shape and Group Shape can be children of dsp:spTree and dsp:grpSp.
        # Do not process other nodes.
        node_type = node.dml_node.dml_node_type
        if node_type == DmlNodeType.Shape:
            write_shape(node.dml_node, writer)
        elif node_type == DmlNodeType.GroupShape:
            write_group_shape("dsp:grpSp", group, writer)

    builder.end_element(tagName)


def write_shape(shape: DmlShape, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element("dsp:sp")
    builder.write_attribute("modelId", dmldiagramenum.model_id_to_dml(shape.model_id))

    dmlnonvisualpropertieswriter.write_nv_pr("dsp", shape, writer)
    dmlshapepropertieswriter.write("dsp", shape, writer)
    dmlshapestylewriter.write("dsp", shape.style, writer)
    if shape.text_shape is not None:
        dmltextshapewriter.write_dml_shape_text_body(
            "dsp:txBody", shape.text_shape.text_body, writer)
        # WORDSNET-13947 Write proper txXfrm.
        dmlxfrmwriter.write("dsp:txXfrm", shape.text_shape.transform, writer)

    builder.end_element("dsp:sp")