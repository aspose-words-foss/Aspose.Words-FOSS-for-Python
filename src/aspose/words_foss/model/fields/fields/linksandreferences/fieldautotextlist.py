from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
else:
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')


class FieldAutoTextList(Field, IFieldCodeTokenInfoProvider):
    __entry_name_argument_index: int = 0
    __list_style_switch: str = "\\s"
    __screen_tip_switch: str = "\\t"

    @property
    def entry_name(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__entry_name_argument_index)

    @entry_name.setter
    def entry_name(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__entry_name_argument_index, value)

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if switchName == self.__list_style_switch or switchName == self.__screen_tip_switch:
            return FieldSwitchType.HasArgument
        return FieldSwitchType.Unknown

    @property
    def list_style(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__list_style_switch)

    @list_style.setter
    def list_style(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__list_style_switch, value)

    @property
    def screen_tip(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__screen_tip_switch)

    @screen_tip.setter
    def screen_tip(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__screen_tip_switch, value)