from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.rw.nrx.reader.nrxcellprreaderbase import NrxCellPrReaderBase
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.tables.cellpr import CellPr
    from aspose.words_foss.rw.docx.reader.docxannotationreader import DocxAnnotationReader
    from aspose.words_foss.model.revisions.editrevisiontype import EditRevisionType
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
else:
    DocxAnnotationReader = _lazy_import(globals(), 'DocxAnnotationReader', 'aspose.words_foss.rw.docx.reader.docxannotationreader', 'DocxAnnotationReader')
    EditRevisionType = _lazy_import(globals(), 'EditRevisionType', 'aspose.words_foss.model.revisions.editrevisiontype', 'EditRevisionType')

if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxparareader import DocxParaReader


class DocxCellPrReader(NrxCellPrReaderBase):
    def __init__(self, paraReader: "DocxParaReader") -> None:
        super().__init__(paraReader)

    def read_format_specific(self, localName: str, reader: NrxDocumentReaderBase, cellPr: CellPr) -> bool:
        if localName == "tcPrChange":  # aml:annotation
            DocxAnnotationReader.read_cell_pr_revision(reader, cellPr)
            return True
        if localName == "cellIns":
            DocxAnnotationReader.read_edit_revision(reader, cellPr, EditRevisionType.Insertion)
            return True
        if localName == "cellDel":
            DocxAnnotationReader.read_edit_revision(reader, cellPr, EditRevisionType.Deletion)
            return True
        return False