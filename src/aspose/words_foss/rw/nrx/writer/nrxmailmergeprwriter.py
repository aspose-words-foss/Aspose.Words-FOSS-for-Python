from __future__ import annotations
from aspose.words_foss.model.settings.mailmergesettings import MailMergeSettings
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.settings import mailmergeenum
    from aspose.foundation.base import localeconverter
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.nrx.writer.inrxwritercontext import INrxWriterContext
    from aspose.words_foss.model.settings.mailmergecheckerrors import MailMergeCheckErrors
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.settings.odso import Odso
    from aspose.words_foss.model.settings.odsofieldmapdata import OdsoFieldMapData
else:
    mailmergeenum = _lazy_import(globals(), 'mailmergeenum', 'aspose.words_foss.model.settings', 'mailmergeenum')
    localeconverter = _lazy_import(globals(), 'localeconverter', 'aspose.foundation.base', 'localeconverter')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    MailMergeCheckErrors = _lazy_import(globals(), 'MailMergeCheckErrors', 'aspose.words_foss.model.settings.mailmergecheckerrors', 'MailMergeCheckErrors')


class NrxMailMergePrWriter:
    def __init__(self) -> None:
        self.__mail_merge_settings: MailMergeSettings | None = None
        self.__writer: INrxWriterContext | None = None

    def do_write_data_source(self, value: str) -> None:
        raise NotImplementedError

    def do_write_header_source(self, value: str) -> None:
        raise NotImplementedError

    def do_write_odso_source(self, value: str) -> None:
        raise NotImplementedError

    def do_write_odso_type_and_header(self, odso: Odso) -> None:
        raise NotImplementedError

    def do_write_recipient_data(self, odso: Odso) -> None:
        raise NotImplementedError

    def write_core(self, mailMergeSettings: MailMergeSettings, writer: INrxWriterContext) -> None:
        if mailMergeSettings.is_empty:
            return

        self.__mail_merge_settings = mailMergeSettings
        self.__writer = writer

        builder = self.__writer.builder
        builder.start_element("w:mailMerge")

        builder.write_val_required(
            "w:mainDocumentType",
            mailmergeenum.mail_merge_main_document_type_to_xml(
                self.__mail_merge_settings.main_document_type, writer.is_docx),
        )
        builder.write_val_if_true("w:linkToQuery", self.__mail_merge_settings.link_to_query)
        builder.write_val_required(
            "w:dataType",
            mailmergeenum.mail_merge_data_type_to_xml(
                self.__mail_merge_settings.data_type, writer.is_docx),
        )
        builder.write_val_even_if_empty("w:connectString", self.__mail_merge_settings.connect_string)
        builder.write_val("w:query", self.__mail_merge_settings.query)
        self.do_write_data_source(self.__mail_merge_settings.data_source)
        self.do_write_header_source(self.__mail_merge_settings.header_source)
        builder.write_val_if_true(
            "w:doNotSuppressBlankLines", self.__mail_merge_settings.do_not_supress_blank_lines)
        builder.write_val(
            "w:destination",
            mailmergeenum.mail_merge_destination_to_xml(
                self.__mail_merge_settings.destination, writer.is_docx),
        )
        builder.write_val("w:addressFieldName", self.__mail_merge_settings.address_field_name)
        builder.write_val("w:mailSubject", self.__mail_merge_settings.mail_subject)
        builder.write_val_if_true("w:mailAsAttachment", self.__mail_merge_settings.mail_as_attachment)
        builder.write_val_if_true("w:viewMergedData", self.__mail_merge_settings.view_merged_data)
        builder.write_val_if_not_default("w:activeRecord", self.__mail_merge_settings.active_record, 0)
        builder.write_val_if_not_default(
            "w:checkErrors",
            int(self.__mail_merge_settings.check_errors),
            int(MailMergeCheckErrors.Default),
        )
        self.write_odso()

        builder.end_element()  # w:mailMerge

    def write_field_map_data(self, fieldMapData: OdsoFieldMapData, builder: NrxXmlBuilder) -> None:
        builder.start_element("w:fieldMapData")

        builder.write_val(
            "w:type",
            mailmergeenum.odso_field_mapping_type_to_xml(fieldMapData.type_, self.__writer.is_docx),
        )
        builder.write_val("w:name", fieldMapData.name)
        builder.write_val("w:mappedName", fieldMapData.mapped_name)

        # MS Word seems to write the column index to DOCX only if the mapping is initialized and always writes to WML.
        if not self.__writer.is_docx or stringutil.has_chars(fieldMapData.name):
            builder.write_val("w:column", fieldMapData.column)

        if self.__writer.is_docx:
            lid_tag = localeconverter.locale_to_docx_tag(int(fieldMapData.language))
        else:
            lid_tag = localeconverter.locale_to_wml_tag(int(fieldMapData.language))

        builder.write_val("w:lid", lid_tag)
        builder.write_val_if_true("w:dynamicAddress", fieldMapData.dynamic_address)

        builder.end_element()  # w:fieldMapData

    def write_odso(self) -> None:
        builder = self.__writer.builder

        builder.start_element("w:odso")

        odso = self.__mail_merge_settings.odso
        builder.write_val("w:udl", odso.udl_connect_string)
        builder.write_val("w:table", odso.table_name)

        self.do_write_odso_source(odso.data_source)

        # The C# converts the char to an integer so that the int overload is chosen.
        col_delim = ord(odso.column_delimiter) if odso.column_delimiter else 0
        builder.write_val_if_not_default("w:colDelim", col_delim, 0)

        self.do_write_odso_type_and_header(odso)

        for field_map_data in odso.field_map_datas:
            self.write_field_map_data(field_map_data, builder)

        self.do_write_recipient_data(odso)

        builder.end_element()  # w:odso