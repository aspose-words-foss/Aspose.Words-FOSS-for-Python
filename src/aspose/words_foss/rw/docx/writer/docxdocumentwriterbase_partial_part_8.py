"""Part 8 of DocxDocumentWriterBase: a mixin that DocxDocumentWriterBase inherits."""
from __future__ import annotations

from aspose.words_foss.model.text.comment import Comment
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.validation.dmltovml import dmlutil
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.text.specialchar import SpecialChar
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    dmlutil = _lazy_import(globals(), 'dmlutil', 'aspose.words_foss.model.validation.dmltovml', 'dmlutil')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class DocxDocumentWriterBase_partial_part_8:
    def end_alternate_content(self, shape: ShapeBase) -> None:
        self._DocxDocumentWriterBase__builder.end_element("mc:Choice")
        self._DocxDocumentWriterBase__builder.start_element("mc:Fallback")
        self._DocxDocumentWriterBase__fallback_deeps += 1

        # Try getting alternate content read from the document.
        if shape.fallback_shape is not None:
            shape.fallback_shape.accept(self)
        # else: FOSS

        self._DocxDocumentWriterBase__builder.end_element("mc:Fallback")
        self._DocxDocumentWriterBase__fallback_deeps -= 1

        self._DocxDocumentWriterBase__builder.end_element("mc:AlternateContent")

    def need_fallback_for_vml(self, shape: ShapeBase) -> bool:
        return (
            shape.is_top_level
            and (shape.fallback_shape is not None)
            and (self.compliance == OoxmlComplianceCore.IsoStrict)
        )

    def visit_comment_end(self, comment: Comment) -> VisitorAction:
        self._DocxDocumentWriterBase__comments_writer.write_end()
        return VisitorAction.Continue

    def visit_comment_start(self, comment: Comment) -> VisitorAction:
        from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
        from aspose.words_foss.rw.docx.writer.docxcommentswriter import DocxCommentsWriter

        if not DocxDocumentWriterBase.can_be_written(comment):
            return VisitorAction.SkipThisNode

        annotation_id = self.id_to_annotation_id(comment.id)

        # Write comment reference.
        # MS Word seems to write rsids for comment references, so do we.
        self._DocxDocumentWriterBase__run_writer.write_run_start(
            comment.run_pr, comment.run_pr, True
        )

        self.write_element_with_id("w:commentReference", annotation_id)
        self._DocxDocumentWriterBase__run_writer.write_run_end(comment.run_pr)

        if self._DocxDocumentWriterBase__comments_writer is None:
            self._DocxDocumentWriterBase__comments_writer = DocxCommentsWriter(self)

        self._DocxDocumentWriterBase__comments_writer.write_start(comment, annotation_id)

        return VisitorAction.Continue

    def visit_drawing_ml_end(self, drawingML: ShapeBase) -> VisitorAction:
        from aspose.words_foss.rw.dml.writer import dmldrawingwriter


        dmldrawingwriter.write_end(drawingML, self)

        if drawingML.is_top_level:
            # FOSS Mirror of the gate in VisitDrawingMLStart.
            if dmlutil.need_fallback(drawingML, self.compliance) and drawingML.fallback_shape is not None:
                self.end_alternate_content(drawingML)
                self._DocxDocumentWriterBase__run_writer.write_run_end(drawingML.run_pr)
            elif self._DocxDocumentWriterBase__fallback_deeps == 0:
                self._DocxDocumentWriterBase__run_writer.write_run_end(drawingML.run_pr)

        # Reset context.
        if (drawingML.dml_node.dml_node_type == DmlNodeType.Chart) or (
            drawingML.dml_node.dml_node_type == DmlNodeType.ChartEx
        ):
            self._DocxDocumentWriterBase__current_dml_chart = None

        return VisitorAction.Continue

    def visit_drawing_ml_start(self, drawingML: ShapeBase) -> VisitorAction:
        from aspose.words_foss.rw.dml.writer import dmldrawingwriter


        # Skip nested DrawingML nodes in charts, they are written as user shapes in a special way.
        # Chart can not contain nested shapes according to 5.7.2.26 part (Reference to Chart Part).
        # Keep DML fallbacks for chartEx shapes.
        current_chart = self._DocxDocumentWriterBase__current_dml_chart
        if current_chart is not None and not (
            (drawingML is current_chart.fallback_shape)
            and dmlutil.need_dml_fallback(current_chart)
        ):
            return VisitorAction.SkipThisNode

        # Set current context, i.e. currently DML chart is in process.
        if (drawingML.dml_node.dml_node_type == DmlNodeType.Chart) or (
            drawingML.dml_node.dml_node_type == DmlNodeType.ChartEx
        ):
            self._DocxDocumentWriterBase__current_dml_chart = drawingML

        if drawingML.is_top_level:
            # FOSS We can't generate a fallback shape (DML->VML conversion needs rendering),
            # so only wrap in mc:AlternateContent when there is an existing FallbackShape to preserve.
            if dmlutil.need_fallback(drawingML, self.compliance) and drawingML.fallback_shape is not None:
                self._DocxDocumentWriterBase__run_writer.write_run_start(drawingML.run_pr, drawingML, True)
                self.start_alternate_content(drawingML)
            elif self._DocxDocumentWriterBase__fallback_deeps == 0:
                # We do not need to open new run if it is already opened for AlternateContent.
                self._DocxDocumentWriterBase__run_writer.write_run_start(drawingML.run_pr, drawingML, True)

        dmldrawingwriter.write_start(drawingML, self)

        return VisitorAction.Continue

    def visit_run(self, run: Run) -> VisitorAction:
        # Skip field code for HYPERLINK field if it is written as hyperlink.
        if self._DocxDocumentWriterBase__fields_writer.skip_this_inline:
            return VisitorAction.Continue

        self._DocxDocumentWriterBase__run_writer.write_inline(run)
        return VisitorAction.Continue

    def visit_special_char(self, specialChar: SpecialChar) -> VisitorAction:
        # WORDSNET-18081 Preserve presentation of "DateShortChar" special character in the document.
        if self.save_options.keep_legacy_control_chars and (
            specialChar.get_text() == controlchar.NonBreakingHyphen
        ):
            self.write_date_short_char_as_field(specialChar)
        else:
            self._DocxDocumentWriterBase__run_writer.write_inline(specialChar)

        return VisitorAction.Continue

    def write_top_level_shape_end(self, shape: ShapeBase) -> None:
        self._DocxDocumentWriterBase__builder.end_element()  # w:pict or w:object
        if self.need_fallback_for_vml(shape):
            self.end_alternate_content(shape)
            self._DocxDocumentWriterBase__run_writer.write_run_end(shape.run_pr)
        elif self._DocxDocumentWriterBase__fallback_deeps == 0:
            self._DocxDocumentWriterBase__run_writer.write_run_end(shape.run_pr)

    def write_top_level_shape_start(self, shape: ShapeBase) -> None:
        if self.need_fallback_for_vml(shape):
            self._DocxDocumentWriterBase__run_writer.write_run_start(shape.run_pr, shape, True)
            self.start_alternate_content(shape)
        elif self._DocxDocumentWriterBase__fallback_deeps == 0:
            # We do not need to open new run if it is already opened for AlternateContent.
            self._DocxDocumentWriterBase__run_writer.write_run_start(shape.run_pr, shape, False)

        # RK This is DOCX specific. Inline OLE objects are written as w:object,
        # but all other shapes are written as w:pict.
        if shape.is_inline and (shape.is_ole_control or shape.is_ole_object):
            # RK There are w:dxaOrig and w:dyaOrig attributes that we don't write here.
            # They seem to be optional so we can live without.
            self._DocxDocumentWriterBase__builder.start_element("w:object")
        else:
            self._DocxDocumentWriterBase__builder.start_element("w:pict")