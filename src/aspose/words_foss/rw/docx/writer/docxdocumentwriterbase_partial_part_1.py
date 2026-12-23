from __future__ import annotations
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.markup.smarttag import SmartTag
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.collections import dictionaryextension
    from aspose.words_foss.rw.docx.writer import docxmathwriter
    from aspose.words_foss.rw.docx.writer import docxsmarttagwriter
    from aspose.words_foss.rw.nrx.writer import nrxcellprwriter
    from aspose.words_foss.model.math.officemath import OfficeMath
    from aspose.words_foss.model.markup.sdt.structureddocumenttagrangeend import StructuredDocumentTagRangeEnd
    from aspose.words_foss.model.markup.sdt.structureddocumenttagrangestart import StructuredDocumentTagRangeStart
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    docxmathwriter = _lazy_import(globals(), 'docxmathwriter', 'aspose.words_foss.rw.docx.writer', 'docxmathwriter')
    docxsmarttagwriter = _lazy_import(globals(), 'docxsmarttagwriter', 'aspose.words_foss.rw.docx.writer', 'docxsmarttagwriter')
    nrxcellprwriter = _lazy_import(globals(), 'nrxcellprwriter', 'aspose.words_foss.rw.nrx.writer', 'nrxcellprwriter')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class DocxDocumentWriterBase_partial_part_1:
    def get_or_create_bi_di_control_char_stack(self, paragraph: Paragraph) -> list[str]:
        bidi_control_chars = dictionaryextension.get_value_or_null(
            self._DocxDocumentWriterBase__para_to_bidi_control_chars, paragraph)
        if bidi_control_chars is None:
            bidi_control_chars = []
            self._DocxDocumentWriterBase__para_to_bidi_control_chars[paragraph] = bidi_control_chars
        return bidi_control_chars

    def visit_cell_end(self, cell: Cell) -> VisitorAction:
        self._DocxDocumentWriterBase__builder.end_element("w:tc")
        return VisitorAction.Continue

    def visit_cell_start(self, cell: Cell) -> VisitorAction:
        self._DocxDocumentWriterBase__builder.start_element("w:tc")
        nrxcellprwriter.write(cell.cell_pr, self)
        return VisitorAction.Continue

    def visit_office_math_end(self, officeMath: OfficeMath) -> VisitorAction:
        docxmathwriter.write_end(self._DocxDocumentWriterBase__builder)
        return VisitorAction.Continue

    def visit_office_math_start(self, officeMath: OfficeMath) -> VisitorAction:
        docxmathwriter.write_start(officeMath.math_object, officeMath.run_pr, self)
        return VisitorAction.Continue

    def visit_paragraph_end(self, para: Paragraph) -> VisitorAction:
        # Close "w:dir" and "w:bdo" elements for the current paragraph if any.
        bidi_control_chars = dictionaryextension.get_value_or_null(
            self._DocxDocumentWriterBase__para_to_bidi_control_chars, para)
        if bidi_control_chars is not None:
            while len(bidi_control_chars) > 0:
                self._DocxDocumentWriterBase__builder.end_element(bidi_control_chars.pop())

        self._DocxDocumentWriterBase__builder.end_element("w:p")

        if self._progress_processor is not None:
            self._progress_processor.step()

        return VisitorAction.Continue

    def visit_smart_tag_end(self, smartTag: SmartTag) -> VisitorAction:
        docxsmarttagwriter.write_end(self._DocxDocumentWriterBase__builder)
        return VisitorAction.Continue

    def visit_smart_tag_start(self, smartTag: SmartTag) -> VisitorAction:
        docxsmarttagwriter.write_start(smartTag, self._DocxDocumentWriterBase__builder)
        return VisitorAction.Continue

    def visit_structured_document_tag_end(self, sdt: StructuredDocumentTag) -> VisitorAction:
        from aspose.words_foss.rw.docx.writer import docxsdtwriter
        docxsdtwriter.write_end(sdt, self)
        return VisitorAction.Continue

    def visit_structured_document_tag_range_end(self, rangeEnd: StructuredDocumentTagRangeEnd) -> VisitorAction:
        id_ = rangeEnd.id
        range_start = self._DocxDocumentWriterBase__sdt_range_start_map[id_]
        sdt = range_start.internal_sdt if range_start is not None else None

        # Write SDT only if all parts of "ranged" SDT is found.
        if argumentutil.both_are_not_null(sdt, range_start) and StructuredDocumentTag.is_range_valid(range_start, rangeEnd):
            from aspose.words_foss.rw.docx.writer import docxsdtwriter
            docxsdtwriter.write_end(sdt, self)

        return VisitorAction.Continue

    def visit_structured_document_tag_range_start(self, rangeStart: StructuredDocumentTagRangeStart) -> VisitorAction:
        # Here we should write SDT.
        sdt = rangeStart.internal_sdt
        range_end = rangeStart.range_end

        # Write SDT only if all parts of "ranged" SDT is found.
        if argumentutil.both_are_not_null(sdt, range_end) and StructuredDocumentTag.is_range_valid(rangeStart, range_end):
            from aspose.words_foss.rw.docx.writer import docxsdtwriter
            docxsdtwriter.write_start(sdt, self)
            self._DocxDocumentWriterBase__sdt_range_start_map.add(rangeStart.id, rangeStart)

        return VisitorAction.Continue

    def visit_structured_document_tag_start(self, sdt: StructuredDocumentTag) -> VisitorAction:
        from aspose.words_foss.rw.docx.writer import docxsdtwriter
        docxsdtwriter.write_start(sdt, self)
        return VisitorAction.Continue