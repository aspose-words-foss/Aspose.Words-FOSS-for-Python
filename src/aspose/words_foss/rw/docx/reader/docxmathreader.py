from __future__ import annotations
from aspose.words_foss.rw.nrx.reader.nrxmathreaderbase import NrxMathReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxannotationreader import DocxAnnotationReader
    from aspose.words_foss.model.text.imathrunpr import IMathRunPr
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.rw.nrx.reader import nrxmathreaderutil
else:
    nrxmathreaderutil = _lazy_import(globals(), 'nrxmathreaderutil', 'aspose.words_foss.rw.nrx.reader', 'nrxmathreaderutil')


class DocxMathReader(NrxMathReaderBase):
    def __init__(self, reader: NrxDocumentReaderBase, runPrReader: "DocxRunPrReader", inlineReader: "DocxInlineReader", annotationReader: DocxAnnotationReader) -> None:
        super().__init__(reader, runPrReader, inlineReader)
        self.__annotation_reader: DocxAnnotationReader = annotationReader

    def read_format_specific_attribute(self, attrName: str, rPr: IMathRunPr) -> bool:
        if attrName == "del":
            self.__annotation_reader.read_math_run_pr_revision(self.document_reader, rPr, True)
            return True
        if attrName == "ins":
            self.__annotation_reader.read_math_run_pr_revision(self.document_reader, rPr, False)
            return True
        return False

    @staticmethod
    def read_o_math(reader: NrxDocumentReaderBase) -> None:
        from aspose.words_foss.rw.docx.reader import docxreaderfactory
        math_reader = docxreaderfactory.create_math_reader(reader)
        nrxmathreaderutil.read_o_math(math_reader)

    @staticmethod
    def read_o_math_para(reader: NrxDocumentReaderBase) -> None:
        from aspose.words_foss.rw.docx.reader import docxreaderfactory
        math_reader = docxreaderfactory.create_math_reader(reader)
        nrxmathreaderutil.read_o_math_para(math_reader)