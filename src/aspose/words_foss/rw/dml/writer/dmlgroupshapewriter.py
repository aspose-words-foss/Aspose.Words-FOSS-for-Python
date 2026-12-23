from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import bwmode
    from aspose.words_foss.rw.dml.writer import dml3dpropertieswriter
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
    from aspose.words_foss.rw.dml.writer import dmlfillwriter
    from aspose.words_foss.rw.dml.writer import dmlnamespaceutil
    from aspose.words_foss.model.drawing.core.dml import dmlnodetype
    from aspose.words_foss.rw.dml.writer import dmlnonvisualpropertieswriter
    from aspose.words_foss.rw.dml.writer import dmlshapeeffectswriter
    from aspose.words_foss.rw.dml.writer import dmlxfrmwriter
    from aspose.words_foss.model.nodes import nodetype
    from aspose.words_foss.model.saving import ooxmlcompliancecore
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.drawing.core.dml.dmlcompositenode import DmlCompositeNode
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
else:
    bwmode = _lazy_import(globals(), 'bwmode', 'aspose.words_foss.model.drawing.core', 'bwmode')
    dml3dpropertieswriter = _lazy_import(globals(), 'dml3dpropertieswriter', 'aspose.words_foss.rw.dml.writer', 'dml3dpropertieswriter')
    dmlenum = _lazy_import(globals(), 'dmlenum', 'aspose.words_foss.model.drawing.core.dml', 'dmlenum')
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')
    dmlfillwriter = _lazy_import(globals(), 'dmlfillwriter', 'aspose.words_foss.rw.dml.writer', 'dmlfillwriter')
    dmlnamespaceutil = _lazy_import(globals(), 'dmlnamespaceutil', 'aspose.words_foss.rw.dml.writer', 'dmlnamespaceutil')
    dmlnodetype = _lazy_import(globals(), 'dmlnodetype', 'aspose.words_foss.model.drawing.core.dml', 'dmlnodetype')
    dmlnonvisualpropertieswriter = _lazy_import(globals(), 'dmlnonvisualpropertieswriter', 'aspose.words_foss.rw.dml.writer', 'dmlnonvisualpropertieswriter')
    dmlshapeeffectswriter = _lazy_import(globals(), 'dmlshapeeffectswriter', 'aspose.words_foss.rw.dml.writer', 'dmlshapeeffectswriter')
    dmlxfrmwriter = _lazy_import(globals(), 'dmlxfrmwriter', 'aspose.words_foss.rw.dml.writer', 'dmlxfrmwriter')
    nodetype = _lazy_import(globals(), 'nodetype', 'aspose.words_foss.model.nodes', 'nodetype')
    ooxmlcompliancecore = _lazy_import(globals(), 'ooxmlcompliancecore', 'aspose.words_foss.model.saving', 'ooxmlcompliancecore')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')


def get_top_level_parent(dml: ShapeBase) -> ShapeBase:
    if dml.is_top_level:
        return dml

    if (dml.parent_node.node_type != nodetype.NodeType.Shape) and (dml.parent_node.node_type != nodetype.NodeType.GroupShape):
        return None

    return get_top_level_parent(dml.parent_node)


def write_end(writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder
    # Closes either "a:grpSp" or "wpg:wgp".
    builder.end_element()


def write_group_shape_properties(prefix: str, dml: DmlCompositeNode, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    root_tag_name = f"{prefix}:grpSpPr"

    builder.start_element(root_tag_name)

    if (dml.dml_node_type == dmlnodetype.DmlNodeType.WordprocessingGroupShape) or (dml.dml_node_type == dmlnodetype.DmlNodeType.GroupShape):
        builder.write_attribute_if_not_default(
            "bwMode",
            dmlenum.bw_mode_to_dml(dml.bw_mode),
            dmlenum.bw_mode_to_dml(bwmode.BWMode.Default),
        )

    dmlxfrmwriter.write(dml.transform_internal, writer)
    dmlfillwriter.write(dml.fill, writer, False)
    dmlshapeeffectswriter.write(dml.effects, writer, False)
    dml3dpropertieswriter.write_scene_3_d(dml.scene_3_d_properties, writer, False)

    dmlextensionlistwriter.write(dml.extensions, writer)

    builder.end_element(root_tag_name)


def write_start(dml: ShapeBase, writer: DocxDocumentWriterBase) -> None:
    dml_node = dml.dml_node
    grp_sp_type = dml_node.dml_node_type

    if grp_sp_type != dmlnodetype.DmlNodeType.GroupShape and grp_sp_type != dmlnodetype.DmlNodeType.WordprocessingGroupShape:
        raise ArgumentException("Unexpected group shape type.")

    prefix = "a"
    tag = "grpSp"
    is_iso_strict = writer.compliance == ooxmlcompliancecore.OoxmlComplianceCore.IsoStrict

    top_level_parent = get_top_level_parent(dml)
    top_level_parent_type = top_level_parent.dml_node.dml_node_type if top_level_parent is not None else grp_sp_type

    if grp_sp_type != dmlnodetype.DmlNodeType.GroupShape:
        tag = "wgp"
        prefix = "wp" if is_iso_strict else "wpg"

    if (top_level_parent_type == dmlnodetype.DmlNodeType.WordprocessingCanvas) or (top_level_parent_type == dmlnodetype.DmlNodeType.WordprocessingGroupShape):
        prefix = "wp" if is_iso_strict else "wpg"

    # Use the same writer for writing legacy grpSp and wgp.
    # Determine root tag name by group shape type.
    root_tag_name = f"{prefix}:{tag}"
    group_shape = dml_node
    builder = writer.current_builder

    builder.start_element(root_tag_name)

    if grp_sp_type == dmlnodetype.DmlNodeType.WordprocessingGroupShape:
        builder.write_attribute(
            "xmlns:wpg",
            dmlnamespaceutil.get_namespace(dmlnodetype.DmlNodeType.WordprocessingGroupShape, is_iso_strict),
        )

    dmlnonvisualpropertieswriter.write_nv_pr(prefix, group_shape, writer)
    write_group_shape_properties(prefix, group_shape, writer)