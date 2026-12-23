from __future__ import annotations
from aspose.words_foss.model.settings.mailmergesettings import MailMergeSettings
from aspose.words_foss.rw.nrx.writer.nrxmailmergeprwriter import NrxMailMergePrWriter
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.model.settings import mailmergeenum
    from aspose.foundation.base import stringutil
    from aspose.foundation.base import uriutil
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.model.settings.odso import Odso
else:
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    mailmergeenum = _lazy_import(globals(), 'mailmergeenum', 'aspose.words_foss.model.settings', 'mailmergeenum')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')


class DocxMailMergePrWriter(NrxMailMergePrWriter):
    def __init__(self) -> None:
        super().__init__()
        self.__writer: DocxDocumentWriterBase = None

    def do_write_data_source(self, value: str) -> None:
        self.write_source("w:dataSource", self.__writer.rel_types.mail_merge_data_source, value)

    def do_write_header_source(self, value: str) -> None:
        self.write_source("w:headerSource", self.__writer.rel_types.mail_merge_header_source, value)

    def do_write_odso_source(self, value: str) -> None:
        # RK Force escaping ODSO source because it might be a file path and will not be escaped by the packaging code.
        self.write_source("w:src", self.__writer.rel_types.mail_merge_data_source, uriutil.escape_href(value))

    def do_write_odso_type_and_header(self, odso: Odso) -> None:
        self.__writer.current_builder.write_val(
            "w:type",
            mailmergeenum.odso_data_source_type_to_xml(odso.data_source_type, True),
        )
        self.__writer.current_builder.write_val_if_true("w:fHdr", odso.first_row_contains_column_names)

    def do_write_recipient_data(self, odso: Odso) -> None:
        rel_id = self.write_recipient_data_part(odso)
        if stringutil.has_chars(rel_id):
            self.__writer.current_builder.write_relationship_id("w:recipientData", rel_id)

    def write(self, mailMergeSettings: MailMergeSettings, writer: DocxDocumentWriterBase) -> None:
        self.__writer = writer
        self.write_core(mailMergeSettings, writer)

    def write_recipient_data_part(self, odso: Odso) -> str:
        if odso.recipient_datas.count == 0:
            return None

        # This creates a child part of the settings.xml part.
        builder, rel_id = self.__writer.create_child_part_and_builder(
            self.__writer.current_builder.part,
            "recipientData.xml",
            docxcontenttype.MailMergeRecipientData,
            self.__writer.rel_types.mail_merge_recipient_data,
        )

        builder.start_document_with_standard_namespaces("w:recipients")

        for recipient_data in odso.recipient_datas:
            builder.start_element("w:recipientData")
            builder.write_val("w:active", recipient_data.active)
            builder.write_val("w:column", recipient_data.column)  # required
            builder.write_val("w:uniqueTag", recipient_data.unique_tag)  # required
            builder.end_element()  # w:recipientData

        builder.end_document()  # w:recipients

        return rel_id

    def write_source(self, elemName: str, relationshipType: str, value: str) -> None:
        if stringutil.has_chars(value):
            builder = self.__writer.current_builder
            builder.write_relationship_id(elemName, builder.part.rels.add(relationshipType, value, True))