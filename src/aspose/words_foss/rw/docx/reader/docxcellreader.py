from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.rw.nrx.reader.nrxcellreaderbase import NrxCellReaderBase
if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxcellprreader import DocxCellPrReader
    from aspose.words_foss.rw.docx.reader.docxparaprreader import DocxParaPrReader

if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxstoryreader import DocxStoryReader


class DocxCellReader(NrxCellReaderBase):
    def __init__(self, storyReader: "DocxStoryReader", paraPrReader: DocxParaPrReader, cellPrReader: DocxCellPrReader) -> None:
        super().__init__(storyReader, paraPrReader, cellPrReader)