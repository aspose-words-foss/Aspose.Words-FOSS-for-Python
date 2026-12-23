from __future__ import annotations
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.rw.vml import vmlshapewriter
    from aspose.foundation.collections.auto.objtointdictionary import ObjToIntDictionary
    from aspose.words_foss.model.drawing.groupshape import GroupShape
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    vmlshapewriter = _lazy_import(globals(), 'vmlshapewriter', 'aspose.words_foss.rw.vml', 'vmlshapewriter')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class DocxDocumentWriterBase_partial_part_12:
    @property
    def comment_paragraph_to_para_id(self) -> ObjToIntDictionary[Paragraph]:
        return self._DocxDocumentWriterBase__comment_paragraph_to_para_id

    def visit_group_shape_end(self, groupShape: GroupShape) -> VisitorAction:
        if groupShape.markup_language == ShapeMarkupLanguage.Dml:
            return self.visit_drawing_ml_end(groupShape)

        builder = self._DocxDocumentWriterBase__builder
        vmlshapewriter.write_wrap_and_anchor_lock(groupShape, builder)
        builder.end_element("v:group")

        if groupShape.is_top_level:
            self.write_top_level_shape_end(groupShape)

        return VisitorAction.Continue

    def visit_paragraph_start(self, para: Paragraph) -> VisitorAction:
        builder = self._DocxDocumentWriterBase__builder
        builder.start_element("w:p")

        # Actually we should save rsidRDefault here. But we have not found it yet.
        builder.rsid_r = nrxxmlutil.int_to_hex(para.paragraph_break_run_pr[fontattr.RsidR])
        builder.write_attribute("w:rsidR", builder.rsid_r)

        builder.write_attribute(
            "w:rsidRPr",
            nrxxmlutil.int_to_hex(para.paragraph_break_run_pr[fontattr.RsidRPr]),
        )

        # Not found yet.
        # mBuilder.WriteAttribute("w:rsidRDefault", ...)

        builder.write_attribute("w:rsidP", nrxxmlutil.int_to_hex(para.para_pr[paraattr.RsidP]))

        if self.compliance != OoxmlComplianceCore.Ecma376:
            if self.comment_paragraph_to_para_id.contains_key(para):
                # Generated paraId which holds comment tree structure should be written regardless option set.
                builder.write_attribute(
                    "w14:paraId",
                    nrxxmlutil.int_to_hex(self.comment_paragraph_to_para_id[para]),
                )
            else:
                if self.save_options.write_extended_ids:
                    if para.para_id > 0:
                        builder.write_attribute("w14:paraId", nrxxmlutil.int_to_hex(para.para_id))

                    if para.text_id > 0:
                        builder.write_attribute("w14:textId", nrxxmlutil.int_to_hex(para.text_id))

        self.write_para_pr(para)
        return VisitorAction.Continue

    def visit_shape_end(self, shape: Shape) -> VisitorAction:
        if len(self._DocxDocumentWriterBase__dmls_converted_from_vmls) > 0:
            dml = self._DocxDocumentWriterBase__dmls_converted_from_vmls.pop()
            return self.visit_drawing_ml_end(dml)

        if shape.markup_language == ShapeMarkupLanguage.Dml:
            return self.visit_drawing_ml_end(shape)

        # If the shape has child nodes, they are written inside 'v:textbox', which is a child element of 'v:shape'.
        # 'v:textbox' and 'w:txbxContent' elements start is written inside VmlShapeWriter in this case.
        # That's why you don't see starting of these elements here in WmlWriter.
        builder = self._DocxDocumentWriterBase__builder
        if shape.has_child_nodes:
            builder.end_element("w:txbxContent")
            builder.end_element("v:textbox")

        # shape element is NOT written for OLE controls that are inline.
        vmlshapewriter.write_wrap_and_anchor_lock(shape, builder)
        builder.end_element()  # "v:shape" or "v:oval", "v:rect" etc.
        if shape.is_ole:
            self.write_ole(shape)

        if shape.is_top_level:
            self.write_top_level_shape_end(shape)

        if shape.is_hyperlinked_inline:
            self._DocxDocumentWriterBase__fields_writer.write_hyperlink_end()

        return VisitorAction.Continue

    def write_ole(self, shape: Shape) -> None:

        shape_type = shape.shape_type
        if shape_type == ShapeType.OleObject:
            self.write_ole_object(shape)
        elif shape_type == ShapeType.OleControl:
            self.write_ole_control(shape)
        else:
            # Do nothing.
            pass