from __future__ import annotations

from aspose.words_foss.rw.nrx.writer.nrxrunprwriterbase import NrxRunPrWriterBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.nrx.writer.inrxwritercontext import INrxWriterContext
    from aspose.words_foss.model.math.mathlinebreak import MathLineBreak
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.rw.docx.writer import docxmathwriter
else:
    docxmathwriter = _lazy_import(globals(), 'docxmathwriter', 'aspose.words_foss.rw.docx.writer', 'docxmathwriter')


class DocxRunPrWriter(NrxRunPrWriterBase):
    __instance: DocxRunPrWriter = None

    def __init__(self) -> None:
        super().__init__()

    @staticmethod
    def instance() -> DocxRunPrWriter:
        if DocxRunPrWriter.__instance is None:
            DocxRunPrWriter.__instance = DocxRunPrWriter()
        return DocxRunPrWriter.__instance

    def is_write_math_pr(self, writer: INrxWriterContext) -> bool:
        return writer.is_docx

    def write_math_line_break(self, mathLineBreak: MathLineBreak, builder: NrxXmlBuilder) -> None:
        docxmathwriter.write_line_break(mathLineBreak, builder)