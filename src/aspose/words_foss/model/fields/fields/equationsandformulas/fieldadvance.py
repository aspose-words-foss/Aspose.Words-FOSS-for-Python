from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
else:
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')


class FieldAdvance(Field, IFieldCodeTokenInfoProvider):
    __down_offset_switch: str = "\\d"
    __left_offset_switch: str = "\\l"
    __right_offset_switch: str = "\\r"
    __up_offset_switch: str = "\\u"
    __horizontal_position_switch: str = "\\x"
    __vertical_position_switch: str = "\\y"

    @property
    def down_offset(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__down_offset_switch)

    @down_offset.setter
    def down_offset(self, value: str) -> None:
        self.field_code_cache.set_switch_as_double(self.__down_offset_switch, value)

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if switchName in (
            self.__down_offset_switch,
            self.__left_offset_switch,
            self.__right_offset_switch,
            self.__up_offset_switch,
            self.__horizontal_position_switch,
            self.__vertical_position_switch,
        ):
            return FieldSwitchType.HasArgument
        return FieldSwitchType.Unknown

    @property
    def horizontal_position(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__horizontal_position_switch)

    @horizontal_position.setter
    def horizontal_position(self, value: str) -> None:
        self.field_code_cache.set_switch_as_double(self.__horizontal_position_switch, value)

    @property
    def left_offset(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__left_offset_switch)

    @left_offset.setter
    def left_offset(self, value: str) -> None:
        self.field_code_cache.set_switch_as_double(self.__left_offset_switch, value)

    @property
    def right_offset(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__right_offset_switch)

    @right_offset.setter
    def right_offset(self, value: str) -> None:
        self.field_code_cache.set_switch_as_double(self.__right_offset_switch, value)

    @property
    def up_offset(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__up_offset_switch)

    @up_offset.setter
    def up_offset(self, value: str) -> None:
        self.field_code_cache.set_switch_as_double(self.__up_offset_switch, value)

    @property
    def vertical_position(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__vertical_position_switch)

    @vertical_position.setter
    def vertical_position(self, value: str) -> None:
        self.field_code_cache.set_switch_as_double(self.__vertical_position_switch, value)