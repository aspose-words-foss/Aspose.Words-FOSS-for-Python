from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fields.numbering.fieldnumutil import FieldNumUtil
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    FieldNumUtil = _lazy_import(globals(), 'FieldNumUtil', 'aspose.words_foss.model.fields.fields.numbering.fieldnumutil', 'FieldNumUtil')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')


class FieldAutoNumLgl(Field, IFieldCodeTokenInfoProvider):
    __remove_trailing_period_switch: str = "\\e"
    __separator_character_switch: str = "\\s"

    def get_fake_result(self) -> NodeRange:
        return FieldNumUtil.get_fake_result_node_range(self)

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if switchName == self.__remove_trailing_period_switch:
            return FieldSwitchType.Flag
        if switchName == self.__separator_character_switch:
            return FieldSwitchType.HasArgument
        return FieldSwitchType.Unknown

    @property
    def remove_trailing_period(self) -> bool:
        return self.field_code_cache.has_switch(self.__remove_trailing_period_switch)

    @remove_trailing_period.setter
    def remove_trailing_period(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__remove_trailing_period_switch, value)

    @property
    def separator_character(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__separator_character_switch)

    @separator_character.setter
    def separator_character(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__separator_character_switch, value)

    @property
    def separator_character_core(self) -> str:
        return FieldNumUtil.get_separator_character_core(self.separator_character)