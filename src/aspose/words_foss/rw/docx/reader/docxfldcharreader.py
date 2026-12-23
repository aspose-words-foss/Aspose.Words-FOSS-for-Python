from __future__ import annotations
from aspose.words_foss.rw.nrx.reader.nrxfldcharreaderbase import NrxFldCharReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader import docxffdatareader
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.text.runpr import RunPr
else:
    docxffdatareader = _lazy_import(globals(), 'docxffdatareader', 'aspose.words_foss.rw.docx.reader', 'docxffdatareader')


class DocxFldCharReader(NrxFldCharReaderBase):

    def read_format_specific_attribute(self, attrName: str, reader: NrxDocumentReaderBase, runPr: RunPr) -> bool:
        if attrName == "ffData":
            docxffdatareader.read(reader.xml_reader, reader.compliance_info)
            return True
        return False