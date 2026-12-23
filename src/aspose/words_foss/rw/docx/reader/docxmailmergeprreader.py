from __future__ import annotations
from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.rw.nrx.reader.nrxmailmergeprreaderbase import NrxMailMergePrReaderBase
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.settings.odso import Odso


class DocxMailMergePrReader(NrxMailMergePrReaderBase):

    def read_recipient_data(self, reader: NrxDocumentReaderBase, odso: Odso) -> None:
        doc_reader: DocxDocumentReaderBase = reader

        rel_id = doc_reader.xml_reader.read_id()
        doc_reader.switch_to_part_reader_by_rel_id(rel_id)
        try:
            xml_reader = doc_reader.xml_reader

            # Word 2007 Beta writes this data in a different format; only the
            # main namespace is read.
            if xml_reader.namespace_uri != DocxNamespaces.get_namespace(
                    DocxNamespace.Main, doc_reader.compliance_info.is_iso_strict):
                return

            while xml_reader.read_child("recipients"):
                if xml_reader.local_name == "recipientData":
                    super().read_recipient_data(doc_reader, odso)
                else:
                    xml_reader.ignore_element()
        finally:
            doc_reader.restore_part_reader()