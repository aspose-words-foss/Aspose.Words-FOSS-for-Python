from __future__ import annotations
from typing import TYPE_CHECKING
import base64

from aspose.foundation.base.language import Language
from aspose.words_foss.model.settings.mailmergesettings import MailMergeSettings
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import localeconverter
    from aspose.foundation.base import uriutil
    from dotnet.encoding import Encoding
    from aspose.words_foss.model.settings.mailmergecheckerrors import MailMergeCheckErrors
    from aspose.words_foss.model.settings.mailmergeenum import xml_to_mail_merge_data_type
    from aspose.words_foss.model.settings.mailmergeenum import xml_to_mail_merge_destination
    from aspose.words_foss.model.settings.mailmergeenum import xml_to_mail_merge_main_document_type
    from aspose.words_foss.model.settings.mailmergeenum import xml_to_odso_data_source_type
    from aspose.words_foss.model.settings.mailmergeenum import xml_to_odso_field_mapping_type
    from aspose.words_foss.model.settings.mailmergemaindocumenttype import MailMergeMainDocumentType
    from aspose.words_foss.model.settings.odso import Odso
    from aspose.words_foss.model.settings.odsofieldmapdata import OdsoFieldMapData
    from aspose.words_foss.model.settings.odsorecipientdata import OdsoRecipientData
else:
    localeconverter = _lazy_import(globals(), 'localeconverter', 'aspose.foundation.base', 'localeconverter')
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MailMergeCheckErrors = _lazy_import(globals(), 'MailMergeCheckErrors', 'aspose.words_foss.model.settings.mailmergecheckerrors', 'MailMergeCheckErrors')
    xml_to_mail_merge_data_type = _lazy_import(globals(), 'xml_to_mail_merge_data_type', 'aspose.words_foss.model.settings.mailmergeenum', 'xml_to_mail_merge_data_type')
    xml_to_mail_merge_destination = _lazy_import(globals(), 'xml_to_mail_merge_destination', 'aspose.words_foss.model.settings.mailmergeenum', 'xml_to_mail_merge_destination')
    xml_to_mail_merge_main_document_type = _lazy_import(globals(), 'xml_to_mail_merge_main_document_type', 'aspose.words_foss.model.settings.mailmergeenum', 'xml_to_mail_merge_main_document_type')
    xml_to_odso_data_source_type = _lazy_import(globals(), 'xml_to_odso_data_source_type', 'aspose.words_foss.model.settings.mailmergeenum', 'xml_to_odso_data_source_type')
    xml_to_odso_field_mapping_type = _lazy_import(globals(), 'xml_to_odso_field_mapping_type', 'aspose.words_foss.model.settings.mailmergeenum', 'xml_to_odso_field_mapping_type')
    MailMergeMainDocumentType = _lazy_import(globals(), 'MailMergeMainDocumentType', 'aspose.words_foss.model.settings.mailmergemaindocumenttype', 'MailMergeMainDocumentType')
    OdsoFieldMapData = _lazy_import(globals(), 'OdsoFieldMapData', 'aspose.words_foss.model.settings.odsofieldmapdata', 'OdsoFieldMapData')
    OdsoRecipientData = _lazy_import(globals(), 'OdsoRecipientData', 'aspose.words_foss.model.settings.odsorecipientdata', 'OdsoRecipientData')

if TYPE_CHECKING:
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase


class NrxMailMergePrReaderBase:
    def read(self, reader: "NrxDocumentReaderBase", mailMergeSettings: MailMergeSettings) -> None:
        xml_reader = reader.xml_reader

        # The spec says this is the default value, but it is only the default when the
        # mail merge settings are present. Set it as a default when reading the settings.
        mailMergeSettings.main_document_type = MailMergeMainDocumentType.FormLetters

        while xml_reader.read_child("mailMerge"):
            name = xml_reader.local_name
            if name == "activeRecord":  # docx and wml
                mailMergeSettings.active_record = xml_reader.read_int_val()
            elif name == "addressFieldName":  # docx and wml
                mailMergeSettings.address_field_name = xml_reader.read_val()
            elif name == "checkErrors":  # docx and wml
                mailMergeSettings.check_errors = MailMergeCheckErrors(xml_reader.read_int_val())
            elif name == "connectString":  # docx and wml
                connect_string = xml_reader.read_val()
                if connect_string:
                    mailMergeSettings.connect_string = connect_string
            elif name == "dataSource":  # docx and wml
                mailMergeSettings.data_source = (
                    reader.get_relationship_target(xml_reader.read_id())
                    if reader.is_docx
                    else xml_reader.read_val()
                )
            elif name == "dataType":  # docx and wml
                mailMergeSettings.data_type = xml_to_mail_merge_data_type(xml_reader.read_val())
            elif name == "destination":  # docx and wml
                mailMergeSettings.destination = xml_to_mail_merge_destination(xml_reader.read_val())
            elif name == "doNotSuppressBlankLines":  # docx and wml
                mailMergeSettings.do_not_supress_blank_lines = xml_reader.read_bool_val()
            elif name == "headerSource":  # docx and wml
                mailMergeSettings.header_source = (
                    reader.get_relationship_target(xml_reader.read_id())
                    if reader.is_docx
                    else xml_reader.read_val()
                )
            elif name == "linkToQuery":  # docx and wml
                mailMergeSettings.link_to_query = xml_reader.read_bool_val()
            elif name == "mailAsAttachment":  # docx and wml
                mailMergeSettings.mail_as_attachment = xml_reader.read_bool_val()
            elif name == "mailSubject":  # docx and wml
                mailMergeSettings.mail_subject = xml_reader.read_val()
            elif name == "mainDocumentType":  # docx and wml
                mailMergeSettings.main_document_type = xml_to_mail_merge_main_document_type(
                    xml_reader.read_val()
                )
            elif name == "odso":  # docx and wml
                self.read_odso(reader, mailMergeSettings.odso)
            elif name == "query":  # docx and wml
                mailMergeSettings.query = xml_reader.read_val()
            elif name == "viewMergedData":  # docx and wml
                mailMergeSettings.view_merged_data = xml_reader.read_bool_val()
            else:
                # "defaultSQL" (WML only) and anything else is ignored.
                xml_reader.ignore_element()

    @staticmethod
    def read_field_map_data(reader: "NrxDocumentReaderBase", odso: Odso) -> None:
        xml_reader = reader.xml_reader
        result = OdsoFieldMapData()

        while xml_reader.read_child("fieldMapData"):
            name = xml_reader.local_name
            if name == "column":  # docx and wml
                result.set_column_safe(xml_reader.read_int_val())
            elif name == "dynamicAddress":  # docx and wml
                result.dynamic_address = xml_reader.read_bool_val()
            elif name == "lid":  # docx and wml
                lid = xml_reader.read_val()
                if reader.is_docx:
                    language = localeconverter.docx_tag_to_locale(lid)
                else:
                    language = localeconverter.wml_tag_to_locale(lid)
                result.language = Language(language)
            elif name == "mappedName":  # docx and wml
                result.mapped_name = xml_reader.read_val()
            elif name == "name":  # docx and wml
                result.name = xml_reader.read_val()
            elif name == "type":  # docx and wml
                result.type_ = xml_to_odso_field_mapping_type(xml_reader.read_val())
            else:
                xml_reader.ignore_element()

        odso.field_map_datas.add(result)

    def read_odso(self, reader: "NrxDocumentReaderBase", odso: Odso) -> None:
        xml_reader = reader.xml_reader

        while xml_reader.read_child("odso"):
            name = xml_reader.local_name
            if name == "colDelim":  # docx and wml
                odso.column_delimiter = chr(xml_reader.read_int_val() & 0xFFFF)
            elif name == "fHdr":  # docx and wml
                odso.first_row_contains_column_names = xml_reader.read_bool_val()
            elif name == "fieldMapData":  # docx and wml
                self.read_field_map_data(reader, odso)
            elif name == "recipientData":  # docx and wml
                self.read_recipient_data(reader, odso)
            elif name == "src":  # docx and wml
                # When reading from DOCX, force unescaping because the path might be
                # incomplete and is not unescaped by the lower level functions.
                if reader.is_docx:
                    odso.data_source = uriutil.unescape_href(
                        reader.get_relationship_target(xml_reader.read_id())
                    )
                else:
                    odso.data_source = xml_reader.read_val()
            elif name == "table":  # docx and wml
                odso.table_name = xml_reader.read_val()
            elif name in ("type", "jdsoType"):  # "type" docx only, "jdsoType" wml only
                odso.data_source_type = xml_to_odso_data_source_type(xml_reader.read_val())
            elif name == "udl":  # docx and wml
                odso.udl_connect_string = xml_reader.read_val()
            else:
                # "filter" and "sort" are WML only and are ignored, as is anything else.
                xml_reader.ignore_element()

    def read_recipient_data(self, reader: "NrxDocumentReaderBase", odso: Odso) -> None:
        xml_reader = reader.xml_reader
        result = OdsoRecipientData()

        while xml_reader.read_child("recipientData"):
            name = xml_reader.local_name
            if name == "active":
                result.active = xml_reader.read_bool_val()
            elif name == "column":
                result.column = xml_reader.read_int_val()
            elif name == "uniqueTag":
                # Word 2007 in DOCX writes base64 encoded, but for WordML this seems to be just plain bytes.
                if reader.is_docx:
                    result.unique_tag = list(base64.b64decode(xml_reader.read_val()))
                else:
                    result.unique_tag = Encoding.unicode.get_bytes(xml_reader.read_val())
            elif name == "hash":  # wml only
                result.hash = xml_reader.read_int_val()
            else:
                xml_reader.ignore_element()

        odso.recipient_datas.add(result)