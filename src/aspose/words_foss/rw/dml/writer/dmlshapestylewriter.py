from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.writer import dmlcolorwriter
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    from aspose.words_foss.model.drawing.core.dml.styles.dmleffectreference import DmlEffectReference
    from aspose.words_foss.model.drawing.core.dml.styles.dmlfillreference import DmlFillReference
    from aspose.words_foss.model.drawing.core.dml.styles.dmlfontreference import DmlFontReference
    from aspose.words_foss.model.drawing.core.dml.styles.dmllinereference import DmlLineReference
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.drawing.core.dml.dmlshapebase import DmlShapeBase
    from aspose.words_foss.model.drawing.core.dml.styles.dmlshapestyle import DmlShapeStyle
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from dotnet.exceptions import ArgumentException
else:
    dmlcolorwriter = _lazy_import(globals(), 'dmlcolorwriter', 'aspose.words_foss.rw.dml.writer', 'dmlcolorwriter')
    dmlenum = _lazy_import(globals(), 'dmlenum', 'aspose.words_foss.model.drawing.core.dml', 'dmlenum')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')


@overload
def write(dmlShapeBase: DmlShapeBase, writer: DocxDocumentWriterBase, /) -> None: ...
@overload
def write(prefix: str, shapeStyle: DmlShapeStyle, writer: DocxDocumentWriterBase, /) -> None: ...
def write(dmlShapeBase: DmlShapeBase | str, writer: DocxDocumentWriterBase | DmlShapeStyle, writer_3: DocxDocumentWriterBase = ..., /) -> None:
    if writer_3 is Ellipsis:
        dml_shape_base = dmlShapeBase
        doc_writer = writer
        node_type = dml_shape_base.dml_node_type
        if node_type == DmlNodeType.Picture:
            prefix = "pic"
        elif node_type == DmlNodeType.Shape or node_type == DmlNodeType.ConnectorShape:
            prefix = "a"
        elif node_type == DmlNodeType.WordprocessingShape:
            prefix = "wps"
        else:
            raise ArgumentException("Unexpected Dml node type.")
        write(prefix, dml_shape_base.style, doc_writer)
        return

    prefix = dmlShapeBase
    shape_style = writer
    doc_writer = writer_3
    if shape_style is None or shape_style.is_empty:
        return

    builder = doc_writer.current_builder

    root_tag_name = ("" if prefix is None else prefix) + ":style"

    builder.start_element(root_tag_name)

    write_dml_line_reference(shape_style.line_reference, doc_writer)
    write_dml_fill_reference(shape_style.fill_reference, doc_writer)
    write_dml_effect_ref(shape_style.effect_reference, doc_writer)
    write_dml_font_reference(shape_style.font_reference, doc_writer)

    builder.end_element(root_tag_name)


def write_dml_effect_ref(effectRef: DmlEffectReference, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element("a:effectRef")
    builder.write_attribute("idx", effectRef.style_matrix_index, 0)
    dmlcolorwriter.write(effectRef.color, writer)
    builder.end_element("a:effectRef")


def write_dml_fill_reference(fillRef: DmlFillReference, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element("a:fillRef")
    builder.write_attribute("idx", fillRef.style_matrix_index, 0)
    dmlcolorwriter.write(fillRef.color, writer)
    builder.end_element("a:fillRef")


def write_dml_font_reference(fontRef: DmlFontReference, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element("a:fontRef")
    builder.write_attribute("idx", dmlenum.font_collection_index_to_dml(fontRef.font_collection_index), 0)
    dmlcolorwriter.write(fontRef.color, writer)
    builder.end_element("a:fontRef")


def write_dml_line_reference(lineRef: DmlLineReference, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element("a:lnRef")
    builder.write_attribute("idx", lineRef.style_matrix_index, 0)
    dmlcolorwriter.write(lineRef.color, writer)
    builder.end_element("a:lnRef")