from __future__ import annotations
import datetime

from aspose.words_foss.model.markup.sdt.sdtcontrolproperties import SdtControlProperties
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.markup.sdt.sdtcalendartype import SdtCalendarType
    from aspose.words_foss.model.markup.sdt.sdtdatestorageformat import SdtDateStorageFormat
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
else:
    SdtCalendarType = _lazy_import(globals(), 'SdtCalendarType', 'aspose.words_foss.model.markup.sdt.sdtcalendartype', 'SdtCalendarType')
    SdtDateStorageFormat = _lazy_import(globals(), 'SdtDateStorageFormat', 'aspose.words_foss.model.markup.sdt.sdtdatestorageformat', 'SdtDateStorageFormat')
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')


class SdtDate(SdtControlProperties):
    EmptyLid: int = -1

    def __init__(self) -> None:
        super().__init__()
        self.__date_format: str = ""
        self.__full_date: datetime.datetime = datetime.datetime.min
        self.__calendar_type: SdtCalendarType = SdtCalendarType.Default
        self.__lid: int = SdtDate.EmptyLid
        self.__store_mapped_data_as: SdtDateStorageFormat = SdtDateStorageFormat.Default
        self.__need_to_update_content: bool = False

    @property
    def calendar_type(self) -> SdtCalendarType:
        return self.__calendar_type

    @calendar_type.setter
    def calendar_type(self, value: SdtCalendarType) -> None:
        self.__calendar_type = value

    @property
    def date_format(self) -> str:
        return self.__date_format

    @date_format.setter
    def date_format(self, value: str) -> None:
        if self.__date_format != value:
            self.need_to_update_content = True
        self.__date_format = value

    @property
    def full_date(self) -> datetime.datetime:
        return self.__full_date

    @full_date.setter
    def full_date(self, value: datetime.datetime) -> None:
        if self.__full_date != value:
            self.need_to_update_content = True
        self.__full_date = value

    @property
    def lid(self) -> int:
        return self.__lid

    @lid.setter
    def lid(self, value: int) -> None:
        if self.__lid != value:
            self.need_to_update_content = True
        self.__lid = value

    @property
    def need_to_update_content(self) -> bool:
        return self.__need_to_update_content

    @need_to_update_content.setter
    def need_to_update_content(self, value: bool) -> None:
        self.__need_to_update_content = value

    @property
    def store_mapped_data_as(self) -> SdtDateStorageFormat:
        return self.__store_mapped_data_as

    @store_mapped_data_as.setter
    def store_mapped_data_as(self, value: SdtDateStorageFormat) -> None:
        self.__store_mapped_data_as = value

    @property
    def type_(self) -> SdtType:
        return SdtType.Date