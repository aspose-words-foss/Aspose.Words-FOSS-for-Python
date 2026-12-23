from __future__ import annotations
from aspose.words_foss.model.text.comment import Comment
from aspose.words_foss.model.footnotes.footnote import Footnote
from aspose.words_foss.rw.nrx.reader.nrxrunreaderbase import NrxRunReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader import docxaltchunkreader
    from aspose.words_foss.rw.docx.reader.docxannotationreader import DocxAnnotationReader
    from aspose.words_foss.rw.docx.reader.docxfldcharreader import DocxFldCharReader
    from aspose.words_foss.rw.docx.reader.docxhyperlinkreader import DocxHyperlinkReader
    from aspose.words_foss.rw.docx.reader.docxparareader import DocxParaReader
    from aspose.words_foss.rw.docx.reader.docxrunprreader import DocxRunPrReader
    from aspose.words_foss.model.footnotes.footnotetype import FootnoteType
    from aspose.words_foss.rw.nrx.reader.inrxvmlreader import INrxVmlReader
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.rw.nrx.reader.nrxfldsimplereader import NrxFldSimpleReader
    from aspose.words_foss.rw.nrx.reader.nrxstoryreaderbase import NrxStoryReaderBase
    from aspose.words_foss.model.text.runpr import RunPr
else:
    docxaltchunkreader = _lazy_import(globals(), 'docxaltchunkreader', 'aspose.words_foss.rw.docx.reader', 'docxaltchunkreader')


class DocxRunReader(NrxRunReaderBase):
    def __init__(self, storyReader: NrxStoryReaderBase, runPrReader: DocxRunPrReader, paraReader: DocxParaReader, fldCharReader: DocxFldCharReader, fldSimpleReader: NrxFldSimpleReader, hyperlinkReader: DocxHyperlinkReader, annotationReader: DocxAnnotationReader, vmlReader: INrxVmlReader) -> None:
        super().__init__(storyReader, runPrReader, paraReader, fldCharReader, fldSimpleReader, hyperlinkReader, vmlReader)
        self.__annotation_reader: DocxAnnotationReader = annotationReader

    def get_comment(self, reader: NrxDocumentReaderBase, runPr: RunPr) -> Comment:
        id = reader.xml_reader.read_int_attribute("id", 0)
        return reader.get_comment_by_id(id)

    def get_footnote(self, reader: NrxDocumentReaderBase, id: int, footnoteType: FootnoteType, runPr: RunPr) -> Footnote:
        return reader.get_footnote_by_id(footnoteType, id)

    def read_format_specific(self, localName: str, reader: NrxDocumentReaderBase, runPr: RunPr) -> bool:
        if localName == "altChunk":
            docxaltchunkreader.read(reader)
            return True
        if localName == "del":
            # WORDSNET-10596 there are revision 'del' elements inside math <m:r>.
            self.__annotation_reader.read_math_run_pr_revision(reader, runPr, True)
            return True
        if localName == "ins":
            # WORDSNET-10596 there are revision 'ins' elements inside math <m:r>.
            self.__annotation_reader.read_math_run_pr_revision(reader, runPr, False)
            return True
        return False

    def read_table(self, reader: NrxDocumentReaderBase) -> None:
        from aspose.words_foss.rw.docx.reader import docxtablereader
        docxtablereader.read(reader)