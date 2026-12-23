from __future__ import annotations
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.writer import dmldrawingwriter
    from aspose.words_foss.model.saving import ooxmlcompliancecore
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.drawing import shapemarkuplanguage
    from aspose.words_foss.rw.vml import vmlshapewriter
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
else:
    dmldrawingwriter = _lazy_import(globals(), 'dmldrawingwriter', 'aspose.words_foss.rw.dml.writer', 'dmldrawingwriter')
    ooxmlcompliancecore = _lazy_import(globals(), 'ooxmlcompliancecore', 'aspose.words_foss.model.saving', 'ooxmlcompliancecore')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    shapemarkuplanguage = _lazy_import(globals(), 'shapemarkuplanguage', 'aspose.words_foss.model.drawing', 'shapemarkuplanguage')
    vmlshapewriter = _lazy_import(globals(), 'vmlshapewriter', 'aspose.words_foss.rw.vml', 'vmlshapewriter')
    DocxBuilder = _lazy_import(globals(), 'DocxBuilder', 'aspose.words_foss.rw.nrx.writer.docxbuilder', 'DocxBuilder')
    DocxDocumentWriterBase = _lazy_import(globals(), 'DocxDocumentWriterBase', 'aspose.words_foss.rw.docx.writer.docxdocumentwriterbase', 'DocxDocumentWriterBase')


def write(writer: DocxDocumentWriterBase) -> None:
    shape = writer.save_info.Document.background_shape
    if not Shape.is_visible_as_background(shape):
        return

    builder = writer.current_builder
    builder.start_element("w:background")

    color = shape.get_direct_shape_attr_internal(shapeattr.FillColor)
    if color is None:
        color = shape.fill_core.color_internal
    builder.write_attribute_string("w:color", DocxBuilder.get_color_string(color))

    if shape.fallback_shape is not None and writer.compliance == ooxmlcompliancecore.OoxmlComplianceCore.IsoStrict:
        write_alternate_content(shape, writer)
    else:
        write_shape(shape, writer)

    builder.end_element()  # w:background


def write_alternate_content(shape: Shape, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element("mc:AlternateContent")
    builder.start_element("mc:Choice")
    builder.write_attribute("Requires", DocxDocumentWriterBase.get_choice_requires(shape))

    write_shape(shape, writer)

    builder.end_element("mc:Choice")
    builder.start_element("mc:Fallback")

    write_shape(shape.fallback_shape, writer)

    builder.end_element("mc:Fallback")
    builder.end_element("mc:AlternateContent")


def write_shape(shape: ShapeBase, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    if shape.markup_language == shapemarkuplanguage.ShapeMarkupLanguage.Vml:
        vmlshapewriter.write(shape, True, builder, writer)
        builder.end_element()  # v:background
    else:
        dmldrawingwriter.write_start(shape, writer)
        dmldrawingwriter.write_end(shape, writer)