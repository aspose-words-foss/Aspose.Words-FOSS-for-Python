from __future__ import annotations

from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from aspose.words_foss.model.fields.fields.dateandtime.ifieldwithcalendar import IFieldWithCalendar
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.fields.expressions.constants.datetimeconstant import DateTimeConstant
    from aspose.words_foss.model.fields.fields.dateandtime.fielddateutils import resolve_calendar_type
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DateTimeConstant = _lazy_import(globals(), 'DateTimeConstant', 'aspose.words_foss.model.fields.expressions.constants.datetimeconstant', 'DateTimeConstant')
    resolve_calendar_type = _lazy_import(globals(), 'resolve_calendar_type', 'aspose.words_foss.model.fields.fields.dateandtime.fielddateutils', 'resolve_calendar_type')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')


class FieldDate(Field, IFieldCodeTokenInfoProvider, IFieldWithCalendar):
    __use_lunar_calendar_switch: str = "\\h"
    __use_last_format_switch: str = "\\l"
    __use_saka_era_calendar_switch: str = "\\s"
    __use_um_al_qura_calendar_switch: str = "\\u"

    def get_default_date_time_format(self) -> str:
        # Can't use .NET's standard specifier here as Word does not have them.
        return formatterpal.get_short_date_pattern_current()

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if switchName in (
            self.__use_lunar_calendar_switch,
            self.__use_last_format_switch,
            self.__use_saka_era_calendar_switch,
            self.__use_um_al_qura_calendar_switch,
        ):
            return FieldSwitchType.Flag
        return FieldSwitchType.Unknown

    def update_core(self) -> FieldUpdateAction:
        calendar_type = resolve_calendar_type(self)
        return FieldUpdateActionApplyResult(
            self,
            DateTimeConstant(self.fetch_document().current_date_time_cache, calendar_type),
        )

    @property
    def use_last_format(self) -> bool:
        return self.field_code_cache.has_switch(self.__use_last_format_switch)

    @use_last_format.setter
    def use_last_format(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__use_last_format_switch, value)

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