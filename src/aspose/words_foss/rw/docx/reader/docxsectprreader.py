from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.rw.nrx.reader.nrxsectprreaderbase import NrxSectPrReaderBase
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader import docxsettingsreader
else:
    docxsettingsreader = _lazy_import(globals(), 'docxsettingsreader', 'aspose.words_foss.rw.docx.reader', 'docxsettingsreader')

if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxannotationreader import DocxAnnotationReader
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.sections.sectpr import SectPr


class DocxSectPrReader(NrxSectPrReaderBase):
    __annotation_reader: DocxAnnotationReader = None

    def read_format_specific(self, localName: str, reader: NrxDocumentReaderBase, sectPr: SectPr, hasBlockLevelSectPr: bool, hasHeadersFooters: bool) -> None:
        if localName in ("headerReference", "footerReference"):
            if not hasBlockLevelSectPr and not hasHeadersFooters:
                from aspose.words_foss.rw.docx.reader import docxheaderfooterreader
                docxheaderfooterreader.read(reader)
        elif localName in ("footnotePr", "endnotePr"):
            docxsettingsreader.read_footnote_pr(reader, localName, sectPr)
        elif localName == "sectPrChange":
            self.__annotation_reader.read_sect_pr_revision(reader, sectPr)
        else:
            # Ignore.
            pass

    def set_annotation_reader(self, annotationReader: DocxAnnotationReader) -> None:
        self.__annotation_reader = annotationReader