from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
else:
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')


class FieldPrint(Field, IFieldCodeTokenInfoProvider):
    __printer_instructions_argument_index: int = 0
    __post_script_group_switch: str = "\\p"

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if switchName == self.__post_script_group_switch:
            return FieldSwitchType.HasArgument
        return FieldSwitchType.Unknown

    @property
    def post_script_group(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(
            self.__post_script_group_switch)

    @post_script_group.setter
    def post_script_group(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__post_script_group_switch, value)

    @property
    def printer_instructions(self) -> str:
        return self.field_code_cache.get_argument_as_string(
            self.__printer_instructions_argument_index)

    @printer_instructions.setter
    def printer_instructions(self, value: str) -> None:
        self.field_code_cache.set_argument(
            self.__printer_instructions_argument_index, value)