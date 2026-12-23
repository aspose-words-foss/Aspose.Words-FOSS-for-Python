from __future__ import annotations
from aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_2 import write

from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_1 import get_tag_name
    from aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_1 import write_color_style
    from aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_1 import write_external_data
    from aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_1 import write_point
    from aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_1 import write_style
    from aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_1 import write_user_shape_relative
    from aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_1 import write_user_shapes
    from aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_1 import write_user_shapes_core
    from aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_2 import get_tag_prefix
    from aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_2 import is_axis_used
    from aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_2 import write_chart
    from aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_2 import write_chart_data
    from aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_2 import write_colormap_override
    from aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_2 import write_data_table
    from aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_2 import write_format_overrides
    from aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_2 import write_plot_area
    from aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_2 import write_plot_area_region
    from aspose.words_foss.rw.dml.writer.dmlchartspacewriter_partial_part_2 import write_theme_override
    from aspose.words_foss.rw.dml.writer import dmlshapepropertieswriter
    from aspose.words_foss.rw.dml.writer import dmlshapestylewriter
    from aspose.words_foss.rw.dml.writer.dmlfillwriter import write_dml_blip_fill
    from aspose.words_foss.rw.dml.writer.dmlgroupshapewriter import write_group_shape_properties
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.rw.dml.writer.dmlnonvisualpropertieswriter import write_nv_pr
    from aspose.words_foss.rw.dml.writer.dmltextshapewriter import write_dml_shape_text_body
else:
    dmlshapepropertieswriter = _lazy_import(globals(), 'dmlshapepropertieswriter', 'aspose.words_foss.rw.dml.writer', 'dmlshapepropertieswriter')
    dmlshapestylewriter = _lazy_import(globals(), 'dmlshapestylewriter', 'aspose.words_foss.rw.dml.writer', 'dmlshapestylewriter')
    write_dml_blip_fill = _lazy_import(globals(), 'write_dml_blip_fill', 'aspose.words_foss.rw.dml.writer.dmlfillwriter', 'write_dml_blip_fill')
    write_group_shape_properties = _lazy_import(globals(), 'write_group_shape_properties', 'aspose.words_foss.rw.dml.writer.dmlgroupshapewriter', 'write_group_shape_properties')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    write_nv_pr = _lazy_import(globals(), 'write_nv_pr', 'aspose.words_foss.rw.dml.writer.dmlnonvisualpropertieswriter', 'write_nv_pr')
    write_dml_shape_text_body = _lazy_import(globals(), 'write_dml_shape_text_body', 'aspose.words_foss.rw.dml.writer.dmltextshapewriter', 'write_dml_shape_text_body')

if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.model.drawing.core.dml.dmlpicture import DmlPicture
    from aspose.words_foss.model.drawing.core.dml.dmlshape import DmlShape
    from aspose.words_foss.model.drawing.shapebase import ShapeBase


def write_connector_shape(cxnShape: DmlShape, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element("cdr:cxnSp")
    write_nv_pr("cdr", cxnShape, writer)
    dmlshapepropertieswriter.write("cdr", cxnShape, writer)
    dmlshapestylewriter.write("cdr", cxnShape.style, writer)
    builder.end_element("cdr:cxnSp")


def write_group_shape(dml: ShapeBase, writer: DocxDocumentWriterBase) -> None:
    grp_sp = dml.dml_node
    builder = writer.current_builder

    builder.start_element("cdr:grpSp")
    write_nv_pr("cdr", grp_sp, writer)
    write_group_shape_properties("cdr", grp_sp, writer)

    for node in dml.get_child_nodes(NodeType.Any, False):
        write_shape_core(node, writer)

    builder.end_element("cdr:grpSp")


def write_picture_shape(pic: DmlPicture, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element("cdr:pic")
    write_nv_pr("cdr", pic, writer)
    write_dml_blip_fill("cdr", pic.blip_fill, writer)
    dmlshapepropertieswriter.write("cdr", pic, writer)
    dmlshapestylewriter.write("cdr", pic.style, writer)
    builder.end_element("cdr:pic")


def write_shape(shape: DmlShape, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element("cdr:sp")
    write_nv_pr("cdr", shape, writer)
    dmlshapepropertieswriter.write("cdr", shape, writer)
    dmlshapestylewriter.write("cdr", shape.style, writer)

    if shape.text_shape is not None:
        write_dml_shape_text_body("cdr:txBody", shape.text_shape.text_body, writer)

    builder.end_element("cdr:sp")


def write_shape_core(shape: ShapeBase, writer: DocxDocumentWriterBase) -> None:
    dml_node = shape.dml_node
    node_type = dml_node.dml_node_type
    if node_type == DmlNodeType.ConnectorShape:
        write_connector_shape(dml_node, writer)
    elif node_type == DmlNodeType.Shape:
        write_shape(dml_node, writer)
    elif node_type == DmlNodeType.Picture:
        write_picture_shape(dml_node, writer)
    elif node_type == DmlNodeType.GroupShape:
        write_group_shape(shape, writer)