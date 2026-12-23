from __future__ import annotations

import copy

from aspose.foundation.base.argumentutil import check_not_null
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.settings.mailmergecheckerrors import MailMergeCheckErrors
    from aspose.words_foss.model.settings.mailmergedatatype import MailMergeDataType
    from aspose.words_foss.model.settings.mailmergedestination import MailMergeDestination
    from aspose.words_foss.model.settings.mailmergelegacyseparator import MailMergeLegacySeparator
    from aspose.words_foss.model.settings.mailmergemaindocumenttype import MailMergeMainDocumentType
    from aspose.words_foss.model.settings.odso import Odso
else:
    MailMergeCheckErrors = _lazy_import(globals(), 'MailMergeCheckErrors', 'aspose.words_foss.model.settings.mailmergecheckerrors', 'MailMergeCheckErrors')
    MailMergeDataType = _lazy_import(globals(), 'MailMergeDataType', 'aspose.words_foss.model.settings.mailmergedatatype', 'MailMergeDataType')
    MailMergeDestination = _lazy_import(globals(), 'MailMergeDestination', 'aspose.words_foss.model.settings.mailmergedestination', 'MailMergeDestination')
    MailMergeLegacySeparator = _lazy_import(globals(), 'MailMergeLegacySeparator', 'aspose.words_foss.model.settings.mailmergelegacyseparator', 'MailMergeLegacySeparator')
    MailMergeMainDocumentType = _lazy_import(globals(), 'MailMergeMainDocumentType', 'aspose.words_foss.model.settings.mailmergemaindocumenttype', 'MailMergeMainDocumentType')
    Odso = _lazy_import(globals(), 'Odso', 'aspose.words_foss.model.settings.odso', 'Odso')


class MailMergeSettings:
    def __init__(self) -> None:
        self.__active_record: int = 1
        self.__address_field_name: str = ""
        self.__check_errors: MailMergeCheckErrors = MailMergeCheckErrors.Default
        self.__connect_string: str = ""
        self.__data_source: str = ""
        self.__data_type: MailMergeDataType = MailMergeDataType.Default
        self.__destination: MailMergeDestination = MailMergeDestination.Default
        self.__do_not_supress_blank_lines: bool = False
        self.__header_source: str = ""
        self.__link_to_query: bool = False
        self.__mail_as_attachment: bool = False
        self.__mail_subject: str = ""
        self.__main_document_type: MailMergeMainDocumentType = MailMergeMainDocumentType.Default
        self.__odso: Odso = Odso()
        self.__query: str = ""
        self.__view_merged_data: bool = False
        self.__legacy_data_field_separator: MailMergeLegacySeparator = MailMergeLegacySeparator.Semicolon
        self.__legacy_data_row_separator: MailMergeLegacySeparator = MailMergeLegacySeparator.Enter
        self.__legacy_header_field_separator: MailMergeLegacySeparator = MailMergeLegacySeparator.Tab
        self.__legacy_header_row_separator: MailMergeLegacySeparator = MailMergeLegacySeparator.Enter

    @property
    def active_record(self) -> int:
        return self.__active_record

    @active_record.setter
    def active_record(self, value: int) -> None:
        self.__active_record = value

    @property
    def address_field_name(self) -> str:
        return self.__address_field_name

    @address_field_name.setter
    def address_field_name(self, value: str) -> None:
        check_not_null(value, "value")
        self.__address_field_name = value

    @property
    def check_errors(self) -> MailMergeCheckErrors:
        return self.__check_errors

    @check_errors.setter
    def check_errors(self, value: MailMergeCheckErrors) -> None:
        self.__check_errors = value

    def clear(self) -> None:
        self.main_document_type = MailMergeMainDocumentType.NotAMergeDocument
        self.data_type = MailMergeDataType.None_

    def clone(self) -> MailMergeSettings:
        rhs: MailMergeSettings = copy.copy(self)
        rhs.__odso = self.__odso.clone()
        return rhs

    @property
    def connect_string(self) -> str:
        return self.__connect_string

    @connect_string.setter
    def connect_string(self, value: str) -> None:
        check_not_null(value, "value")
        self.__connect_string = value

    @property
    def data_source(self) -> str:
        return self.__data_source

    @data_source.setter
    def data_source(self, value: str) -> None:
        check_not_null(value, "value")
        self.__data_source = value

    @property
    def data_type(self) -> MailMergeDataType:
        return self.__data_type

    @data_type.setter
    def data_type(self, value: MailMergeDataType) -> None:
        self.__data_type = value

    @property
    def destination(self) -> MailMergeDestination:
        return self.__destination

    @destination.setter
    def destination(self, value: MailMergeDestination) -> None:
        self.__destination = value

    @property
    def do_not_supress_blank_lines(self) -> bool:
        return self.__do_not_supress_blank_lines

    @do_not_supress_blank_lines.setter
    def do_not_supress_blank_lines(self, value: bool) -> None:
        self.__do_not_supress_blank_lines = value

    @property
    def header_source(self) -> str:
        return self.__header_source

    @header_source.setter
    def header_source(self, value: str) -> None:
        check_not_null(value, "value")
        self.__header_source = value

    @property
    def is_empty(self) -> bool:
        return (
            (self.main_document_type == MailMergeMainDocumentType.NotAMergeDocument)
            or (self.data_type == MailMergeDataType.None_)
        )

    @property
    def legacy_data_field_separator(self) -> MailMergeLegacySeparator:
        return self.__legacy_data_field_separator

    @legacy_data_field_separator.setter
    def legacy_data_field_separator(self, value: MailMergeLegacySeparator) -> None:
        self.__legacy_data_field_separator = value

    @property
    def legacy_data_row_separator(self) -> MailMergeLegacySeparator:
        return self.__legacy_data_row_separator

    @legacy_data_row_separator.setter
    def legacy_data_row_separator(self, value: MailMergeLegacySeparator) -> None:
        self.__legacy_data_row_separator = value

    @property
    def legacy_header_field_separator(self) -> MailMergeLegacySeparator:
        return self.__legacy_header_field_separator

    @legacy_header_field_separator.setter
    def legacy_header_field_separator(self, value: MailMergeLegacySeparator) -> None:
        self.__legacy_header_field_separator = value

    @property
    def legacy_header_row_separator(self) -> MailMergeLegacySeparator:
        return self.__legacy_header_row_separator

    @legacy_header_row_separator.setter
    def legacy_header_row_separator(self, value: MailMergeLegacySeparator) -> None:
        self.__legacy_header_row_separator = value

    @property
    def link_to_query(self) -> bool:
        return self.__link_to_query

    @link_to_query.setter
    def link_to_query(self, value: bool) -> None:
        self.__link_to_query = value

    @property
    def mail_as_attachment(self) -> bool:
        return self.__mail_as_attachment

    @mail_as_attachment.setter
    def mail_as_attachment(self, value: bool) -> None:
        self.__mail_as_attachment = value

    @property
    def mail_subject(self) -> str:
        return self.__mail_subject

    @mail_subject.setter
    def mail_subject(self, value: str) -> None:
        check_not_null(value, "value")
        self.__mail_subject = value

    @property
    def main_document_type(self) -> MailMergeMainDocumentType:
        return self.__main_document_type

    @main_document_type.setter
    def main_document_type(self, value: MailMergeMainDocumentType) -> None:
        self.__main_document_type = value

    @property
    def odso(self) -> Odso:
        return self.__odso

    @odso.setter
    def odso(self, value: Odso) -> None:
        check_not_null(value, "value")
        self.__odso = value

    @property
    def query(self) -> str:
        return self.__query

    @query.setter
    def query(self, value: str) -> None:
        check_not_null(value, "value")
        self.__query = value

    @property
    def view_merged_data(self) -> bool:
        return self.__view_merged_data

    @view_merged_data.setter
    def view_merged_data(self, value: bool) -> None:
        self.__view_merged_data = value