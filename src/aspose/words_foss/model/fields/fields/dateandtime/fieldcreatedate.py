from __future__ import annotations
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from aspose.words_foss.model.fields.fields.transitional.ifieldinforesultprovider import IFieldInfoResultProvider
from aspose.words_foss.model.fields.fields.dateandtime.ifieldwithcalendar import IFieldWithCalendar
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import datetimeutil
    from aspose.words_foss.model.datetimeformatting.calendartype import CalendarType
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.expressions.constants.datetimeconstant import DateTimeConstant
    from aspose.words_foss.model.fields.fields.dateandtime.fielddateutils import resolve_calendar_type
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.fieldcode.ifieldcode import IFieldCode
else:
    datetimeutil = _lazy_import(globals(), 'datetimeutil', 'aspose.foundation.base', 'datetimeutil')
    CalendarType = _lazy_import(globals(), 'CalendarType', 'aspose.words_foss.model.datetimeformatting.calendartype', 'CalendarType')
    DateTimeConstant = _lazy_import(globals(), 'DateTimeConstant', 'aspose.words_foss.model.fields.expressions.constants.datetimeconstant', 'DateTimeConstant')
    resolve_calendar_type = _lazy_import(globals(), 'resolve_calendar_type', 'aspose.words_foss.model.fields.fields.dateandtime.fielddateutils', 'resolve_calendar_type')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')


class FieldCreateDate(Field, IFieldCodeTokenInfoProvider, IFieldWithCalendar):
    class CreateDateInfoResultProvider(IFieldInfoResultProvider):
        def get_result(self, document: Document, fieldCode: IFieldCode) -> Constant:
            return FieldCreateDate.get_result_internal(document, CalendarType.Gregorian)

    __use_lunar_calendar_switch: str = "\\h"
    __use_saka_era_calendar_switch: str = "\\s"
    __use_um_al_qura_calendar_switch: str = "\\u"

    FieldInfoResultProvider: IFieldInfoResultProvider = CreateDateInfoResultProvider()

    @staticmethod
    def get_result_internal(document: Document, calendarType: CalendarType) -> DateTimeConstant:
        return DateTimeConstant(
            datetimeutil.to_local_time(document.built_in_document_properties.created_time),
            calendarType)

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if (switchName == self.__use_lunar_calendar_switch
                or switchName == self.__use_saka_era_calendar_switch
                or switchName == self.__use_um_al_qura_calendar_switch):
            return FieldSwitchType.Flag
        return FieldSwitchType.Unknown

    def update_core(self) -> FieldUpdateAction:
        document = self.fetch_document()
        calendar_type = resolve_calendar_type(self)
        value = FieldCreateDate.get_result_internal(document, calendar_type)
        return FieldUpdateActionApplyResult(self, value)

    @property
    def use_lunar_calendar(self) -> bool:
        return self.field_code_cache.has_switch(self.__use_lunar_calendar_switch)

    @use_lunar_calendar.setter
    def use_lunar_calendar(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__use_lunar_calendar_switch, value)

    @property
    def use_saka_era_calendar(self) -> bool:
        return self.field_code_cache.has_switch(self.__use_saka_era_calendar_switch)

    @use_saka_era_calendar.setter
    def use_saka_era_calendar(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__use_saka_era_calendar_switch, value)

    @property
    def use_um_al_qura_calendar(self) -> bool:
        return self.field_code_cache.has_switch(self.__use_um_al_qura_calendar_switch)

    @use_um_al_qura_calendar.setter
    def use_um_al_qura_calendar(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__use_um_al_qura_calendar_switch, value)