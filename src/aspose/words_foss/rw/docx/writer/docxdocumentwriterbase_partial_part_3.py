from __future__ import annotations
from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.nrx.writer import nrxparaprwriter
    from aspose.words_foss.rw.docx.writer.docxrunprwriter import DocxRunPrWriter
    from aspose.words_foss.rw.nrx.writer.nrxsectprwriter import NrxSectPrWriter
    from aspose.words_foss.model.text.runpr import RunPr
else:
    nrxparaprwriter = _lazy_import(globals(), 'nrxparaprwriter', 'aspose.words_foss.rw.nrx.writer', 'nrxparaprwriter')
    DocxRunPrWriter = _lazy_import(globals(), 'DocxRunPrWriter', 'aspose.words_foss.rw.docx.writer.docxrunprwriter', 'DocxRunPrWriter')
    NrxSectPrWriter = _lazy_import(globals(), 'NrxSectPrWriter', 'aspose.words_foss.rw.nrx.writer.nrxsectprwriter', 'NrxSectPrWriter')


class DocxDocumentWriterBase_partial_part_3:
    def write_para_pr(self, para: Paragraph) -> None:
        # TODO 6139. See "[MS-OI29500] 2.1.242 Part 1 Section 17.7.5.2, pPr (Paragraph Properties)".
        # Word does not allow the cnfStyle, divId, pPrChange, pStyle, rPr and sectPr elements
        # to be children of the pPr element.
        para_pr = para.para_pr

        # The logic involving pPrStartWritten is implemented to avoid writing empty w:pPr elements.
        p_pr_start_written = nrxparaprwriter.write_start(para_pr, self)

        # if w:pPr start element is not written yet - write it from RunPrWriter.
        # We pass !pPrStartWritten parameter to control that.
        r_pr_written = DocxRunPrWriter.instance().write_for_nodes(
            para.paragraph_break_run_pr, para, not p_pr_start_written, self)

        # If rPr was written inside mRunWriter.WriteProps, then we can be sure that pPr is already written too.
        p_pr_start_written = p_pr_start_written or r_pr_written

        # if the paragraph is a last paragraph of non last section
        if (para is self._DocxDocumentWriterBase__last_paragraph_of_current_section
                and not self._DocxDocumentWriterBase__current_section.is_last_child):
            # If w:pPr start element was not written yet, then we should write it here to enclose w:sectPr element.
            if not p_pr_start_written:
                self._DocxDocumentWriterBase__builder.start_element("w:pPr")
                p_pr_start_written = True

            # In WordML section properties are written inside paragraph properties (w:pPr element) of the last
            # paragraph of a section. However, section properties of the last section of the document are
            # written on document body level (w:body).
            NrxSectPrWriter.write(self._DocxDocumentWriterBase__current_section, self)

        # if w:pPr start element was written, write end element for it here.
        if p_pr_start_written:
            self._DocxDocumentWriterBase__builder.end_element("w:pPr")

    def write_run_pr(self, runPr: RunPr) -> None:
        DocxRunPrWriter.instance().write_for_nodes(runPr, None, False, self)