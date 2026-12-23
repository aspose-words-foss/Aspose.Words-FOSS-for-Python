from __future__ import annotations
from aspose.foundation.collections.bidirectionalmaps.stringtointbidirectionalmap import StringToIntBidirectionalMap
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.settings.mailmergedatatype import MailMergeDataType
    from aspose.words_foss.model.settings.mailmergedestination import MailMergeDestination
    from aspose.words_foss.model.settings.mailmergemaindocumenttype import MailMergeMainDocumentType
    from aspose.words_foss.model.settings.odsodatasourcetype import OdsoDataSourceType
    from aspose.words_foss.model.settings.odsofieldmappingtype import OdsoFieldMappingType
    from aspose.words_foss.model.settings.predefinedmergefieldname import PredefinedMergeFieldName
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    MailMergeDataType = _lazy_import(globals(), 'MailMergeDataType', 'aspose.words_foss.model.settings.mailmergedatatype', 'MailMergeDataType')
    MailMergeDestination = _lazy_import(globals(), 'MailMergeDestination', 'aspose.words_foss.model.settings.mailmergedestination', 'MailMergeDestination')
    MailMergeMainDocumentType = _lazy_import(globals(), 'MailMergeMainDocumentType', 'aspose.words_foss.model.settings.mailmergemaindocumenttype', 'MailMergeMainDocumentType')
    OdsoDataSourceType = _lazy_import(globals(), 'OdsoDataSourceType', 'aspose.words_foss.model.settings.odsodatasourcetype', 'OdsoDataSourceType')
    OdsoFieldMappingType = _lazy_import(globals(), 'OdsoFieldMappingType', 'aspose.words_foss.model.settings.odsofieldmappingtype', 'OdsoFieldMappingType')
    PredefinedMergeFieldName = _lazy_import(globals(), 'PredefinedMergeFieldName', 'aspose.words_foss.model.settings.predefinedmergefieldname', 'PredefinedMergeFieldName')

__static_init_arg_1: list[int] = [
    0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25,
    26, 27, 28, 29,
]
__static_init_arg_0: list[str] = [
    'Unique Identifier', 'Courtesy Title', 'First Name', 'Middle Name', 'Last Name', 'Suffix',
    'Nickname', 'Job Title', 'Company', 'Address 1', 'Address 2', 'City', 'State', 'Postal Code',
    'Country or Region', 'Business Phone', 'Business Fax', 'Home Phone', 'Home Fax',
    'E-mail Address', 'Web Page', 'Spouse Courtesy Title', 'Spouse First Name',
    'Spouse Middle Name', 'Spouse Last Name', 'Spouse Nickname', 'Phonetic Guide for First Name',
    'Phonetic Guide for Last Name', 'Address 3', 'Department',
]
__predefined_merge_field_name_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()


def _static_init() -> None:
    # 30 standard mail merge address fields. Defined in 2.9.162 ODSOPropertyBase in the DOC specification.
    for table_index in range(len(__static_init_arg_0)):
        __predefined_merge_field_name_map.add_entry(__static_init_arg_0[table_index], __static_init_arg_1[table_index])


def mail_merge_data_type_to_xml(value: MailMergeDataType, isDocx: bool) -> str:
    if value == MailMergeDataType.Database:
        return "database" if isDocx else "Access"
    if value == MailMergeDataType.Native:
        return "native" if isDocx else "ODSO"
    if value == MailMergeDataType.Odbc:
        return "odbc" if isDocx else "ODBC"
    if value == MailMergeDataType.Query:
        return "query" if isDocx else "QT"
    if value == MailMergeDataType.Spreadsheet:
        return "spreadsheet" if isDocx else "Excel"
    if value == MailMergeDataType.TextFile:
        return "textFile" if isDocx else "file"
    raise InvalidOperationException("Unknown mail merge data source type.")


def mail_merge_destination_to_xml(value: MailMergeDestination, isDocx: bool) -> str:
    if value == MailMergeDestination.Default:
        return ""
    if value == MailMergeDestination.NewDocument:
        return "newDocument" if isDocx else "new-document"
    if value == MailMergeDestination.Printer:
        return "printer"
    if value == MailMergeDestination.Email:
        return "email"
    if value == MailMergeDestination.Fax:
        return "fax"
    return ""


def mail_merge_main_document_type_to_xml(value: MailMergeMainDocumentType, isDocx: bool) -> str:
    # This has no usual check for .Default because in the model and in OOXML the default value is different.
    if value == MailMergeMainDocumentType.Catalog:
        return "catalog"
    if value == MailMergeMainDocumentType.Email:
        return "email"
    if value == MailMergeMainDocumentType.Envelopes:
        return "envelopes"
    if value == MailMergeMainDocumentType.Fax:
        return "fax"
    if value == MailMergeMainDocumentType.FormLetters:
        return "formLetters" if isDocx else "form-letters"
    if value == MailMergeMainDocumentType.MailingLabels:
        return "mailingLabels" if isDocx else "mailing-labels"
    # It is better to throw here because this value must be written according to the schema.
    raise InvalidOperationException("Unknown mail merge main document type.")


def odso_data_source_type_to_xml(value: OdsoDataSourceType, isDocx: bool) -> str:
    if value == OdsoDataSourceType.Default:
        return ""
    if isDocx:
        if value == OdsoDataSourceType.AddressBook:
            return "addressBook"
        if value == OdsoDataSourceType.Database:
            return "database"
        if value == OdsoDataSourceType.Document1:
            return "document1"
        if value == OdsoDataSourceType.Document2:
            return "document2"
        if value == OdsoDataSourceType.Email:
            return "email"
        if value == OdsoDataSourceType.Legacy:
            return "legacy"
        if value == OdsoDataSourceType.Master:
            return "master"
        if value == OdsoDataSourceType.Native:
            return "native"
        if value == OdsoDataSourceType.Text:
            return "text"
        return ""
    else:
        return str(int(value))


def odso_field_mapping_type_to_xml(value: OdsoFieldMappingType, isDocx: bool) -> str:
    if value == OdsoFieldMappingType.Default:
        return ""
    if value == OdsoFieldMappingType.Column:
        return "dbColumn" if isDocx else "db-column"
    if value == OdsoFieldMappingType.Null:
        return "null"
    return ""


def predefined_merge_field_name_to_string(value: PredefinedMergeFieldName) -> str:
    return __predefined_merge_field_name_map.get_value(int(value), "")


def string_to_predefined_merge_field_name(value: str) -> PredefinedMergeFieldName:
    return PredefinedMergeFieldName(
        __predefined_merge_field_name_map.get_value(value, int(PredefinedMergeFieldName.Invalid))
    )


def xml_to_mail_merge_data_type(value: str) -> MailMergeDataType:
    if value in ("database", "Access"):
        return MailMergeDataType.Database
    if value in ("native", "ODSO"):
        return MailMergeDataType.Native
    if value in ("odbc", "ODBC"):
        return MailMergeDataType.Odbc
    if value in ("query", "QT"):
        return MailMergeDataType.Query
    if value in ("spreadsheet", "Excel"):
        return MailMergeDataType.Spreadsheet
    if value in ("textFile", "file"):
        return MailMergeDataType.TextFile
    return MailMergeDataType.Default


def xml_to_mail_merge_destination(value: str) -> MailMergeDestination:
    if value in ("newDocument", "new-document"):
        return MailMergeDestination.NewDocument
    if value == "printer":
        return MailMergeDestination.Printer
    if value == "email":
        return MailMergeDestination.Email
    if value == "fax":
        return MailMergeDestination.Fax
    return MailMergeDestination.Default


def xml_to_mail_merge_main_document_type(value: str) -> MailMergeMainDocumentType:
    if value == "catalog":
        return MailMergeMainDocumentType.Catalog
    if value == "email":
        return MailMergeMainDocumentType.Email
    if value == "envelopes":
        return MailMergeMainDocumentType.Envelopes
    if value == "fax":
        return MailMergeMainDocumentType.Fax
    if value in ("formLetters", "form-letters"):
        return MailMergeMainDocumentType.FormLetters
    if value in ("mailingLabels", "mailing-labels"):
        return MailMergeMainDocumentType.MailingLabels
    # This returns a value different from .Default because in the model and in OOXML the default value is different.
    return MailMergeMainDocumentType.FormLetters


def xml_to_odso_data_source_type(value: str) -> OdsoDataSourceType:
    if value == "addressBook":
        return OdsoDataSourceType.AddressBook
    if value == "database":
        return OdsoDataSourceType.Database
    if value == "document1":
        return OdsoDataSourceType.Document1
    if value == "document2":
        return OdsoDataSourceType.Document2
    if value == "email":
        return OdsoDataSourceType.Email
    if value == "legacy":
        return OdsoDataSourceType.Legacy
    if value == "master":
        return OdsoDataSourceType.Master
    if value == "native":
        return OdsoDataSourceType.Native
    if value == "text":
        return OdsoDataSourceType.Text
    result = formatterpal.try_parse_int(value)
    if result != -2147483648:
        return OdsoDataSourceType(result)
    return OdsoDataSourceType.Default


def xml_to_odso_field_mapping_type(value: str) -> OdsoFieldMappingType:
    if value in ("dbColumn", "db-column"):
        return OdsoFieldMappingType.Column
    if value == "null":
        return OdsoFieldMappingType.Null
    # These are present only in WML but not in DOCX. Let's default them for now.
    if value in ("address-block", "salutation", "mapped", "barcode"):
        return OdsoFieldMappingType.Default
    return OdsoFieldMappingType.Default


_static_init()