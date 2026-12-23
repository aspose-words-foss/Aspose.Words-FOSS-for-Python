from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.rw.nrx.reader.nrxparaprreaderbase import NrxParaPrReaderBase
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxannotationreader import DocxAnnotationReader
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runpr import RunPr
else:
    DocxAnnotationReader = _lazy_import(globals(), 'DocxAnnotationReader', 'aspose.words_foss.rw.docx.reader.docxannotationreader', 'DocxAnnotationReader')

if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxrunprreader import DocxRunPrReader
    from aspose.words_foss.rw.docx.reader.docxsectprreader import DocxSectPrReader


class DocxParaPrReader(NrxParaPrReaderBase):

    def __init__(self, runPrReader: 'DocxRunPrReader', sectPrReader: 'DocxSectPrReader') -> None:
        super().__init__(runPrReader, sectPrReader)
        self.__annotation_reader: DocxAnnotationReader = None

    def read_format_specific(self, localName: str, reader: NrxDocumentReaderBase, paraPr: ParaPr, runPr: RunPr) -> bool:
        if localName == "pPrChange":
            self.__annotation_reader.read_para_pr_revision(reader, paraPr, runPr)
            return True
        return False

    def read_format_specific_num_pr(self, localName: str, xmlReader: NrxXmlReader, paraPr: ParaPr) -> bool:
        if localName == "ins":
            DocxAnnotationReader.read_numbering_insertion(xmlReader, paraPr)
            return True
        if localName == "numberingChange":
            DocxAnnotationReader.read_numbering_change(xmlReader, paraPr)
            return True
        return False

    def set_annotation_reader(self, annotationReader: DocxAnnotationReader) -> None:
        self.__annotation_reader = annotationReader