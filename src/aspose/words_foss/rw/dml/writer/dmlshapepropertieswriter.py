from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.writer import dml3dpropertieswriter
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
    from aspose.words_foss.rw.dml.writer import dmlfillwriter
    from aspose.words_foss.rw.dml.writer import dmlgeomertywriter
    from aspose.words_foss.model.drawing.core.dml import dmlnodetype
    from aspose.words_foss.rw.dml.writer import dmloutlinewriter
    from aspose.words_foss.rw.dml.writer import dmlshapeeffectswriter
    from aspose.words_foss.rw.dml.writer import dmlxfrmwriter
    from aspose.words_foss.model.saving import ooxmlcompliancecore
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.drawing.core.dml.dmlshapebase import DmlShapeBase
    from aspose.words_foss.model.drawing.core.dml.idmlshapeprsource import IDmlShapePrSource
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
else:
    dml3dpropertieswriter = _lazy_import(globals(), 'dml3dpropertieswriter', 'aspose.words_foss.rw.dml.writer', 'dml3dpropertieswriter')
    dmlenum = _lazy_import(globals(), 'dmlenum', 'aspose.words_foss.model.drawing.core.dml', 'dmlenum')
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')
    dmlfillwriter = _lazy_import(globals(), 'dmlfillwriter', 'aspose.words_foss.rw.dml.writer', 'dmlfillwriter')
    dmlgeomertywriter = _lazy_import(globals(), 'dmlgeomertywriter', 'aspose.words_foss.rw.dml.writer', 'dmlgeomertywriter')
    dmlnodetype = _lazy_import(globals(), 'dmlnodetype', 'aspose.words_foss.model.drawing.core.dml', 'dmlnodetype')
    dmloutlinewriter = _lazy_import(globals(), 'dmloutlinewriter', 'aspose.words_foss.rw.dml.writer', 'dmloutlinewriter')
    dmlshapeeffectswriter = _lazy_import(globals(), 'dmlshapeeffectswriter', 'aspose.words_foss.rw.dml.writer', 'dmlshapeeffectswriter')
    dmlxfrmwriter = _lazy_import(globals(), 'dmlxfrmwriter', 'aspose.words_foss.rw.dml.writer', 'dmlxfrmwriter')
    ooxmlcompliancecore = _lazy_import(globals(), 'ooxmlcompliancecore', 'aspose.words_foss.model.saving', 'ooxmlcompliancecore')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')


@overload
def write(dmlShapeBase: DmlShapeBase, writer: IDmlShapeWriterContext, /) -> None: ...


@overload
def write(prefix: str, prSource: IDmlShapePrSource, writer: IDmlShapeWriterContext, /) -> None: ...


@overload
def write(prefix: str, prSource: IDmlShapePrSource, writer: IDmlShapeWriterContext, writePlaceholderColor: bool, /) -> None: ...


def write(dmlShapeBase: DmlShapeBase | str, writer: IDmlShapeWriterContext | IDmlShapePrSource, writer_3: IDmlShapeWriterContext = ..., writePlaceholderColor: bool = ..., /) -> None:
    if writer_3 is ...:
        # Write(DmlShapeBase, IDmlShapeWriterContext): the root tag comes from the node type.
        is_iso_strict = writer.compliance == ooxmlcompliancecore.OoxmlComplianceCore.IsoStrict
        node_type = dmlShapeBase.dml_node_type
        if node_type == dmlnodetype.DmlNodeType.Picture:
            prefix = "pic"
        elif node_type == dmlnodetype.DmlNodeType.Shape or node_type == dmlnodetype.DmlNodeType.ConnectorShape:
            prefix = "a"
        elif node_type == dmlnodetype.DmlNodeType.WordprocessingShape:
            prefix = "wp" if is_iso_strict else "wps"
        else:
            raise ArgumentException("Unexpected Dml node type.")
        write(prefix, dmlShapeBase, writer)
        return

    if writePlaceholderColor is ...:
        write(dmlShapeBase, writer, writer_3, False)
        return

    prefix = dmlShapeBase
    pr_source = writer
    shape_writer = writer_3
    if pr_source is None:
        return

    builder = shape_writer.builder
    root_tag_name = f"{prefix}:spPr"

    builder.start_element(root_tag_name)

    builder.write_attribute("bwMode", dmlenum.bw_mode_to_dml(pr_source.bw_mode))

    dmlxfrmwriter.write(pr_source.transform, shape_writer)
    dmlgeomertywriter.write(pr_source.geometry, shape_writer)
    dmlfillwriter.write(pr_source.fill, shape_writer, False, writePlaceholderColor)
    dmloutlinewriter.write("a:ln", pr_source.outline, shape_writer)
    dmlshapeeffectswriter.write(pr_source.effects, shape_writer, False)
    dml3dpropertieswriter.write_scene_3_d(pr_source.scene_3_d_properties, shape_writer, False)
    dml3dpropertieswriter.write_shape_3_d(pr_source.shape_3_d_properties, shape_writer, False)
    dmlextensionlistwriter.write(pr_source.sp_pr_extensions, shape_writer)

    builder.end_element(root_tag_name)