from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
else:
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')


class FieldRD(Field, IFieldCodeTokenInfoProvider):
    __file_name_argument_index: int = 0
    __is_path_relative_switch: str = "\\f"

    @property
    def file_name(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__file_name_argument_index)

    @file_name.setter
    def file_name(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__file_name_argument_index, value)

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if switchName == self.__is_path_relative_switch:
            return FieldSwitchType.Flag
        return FieldSwitchType.Unknown

    @property
    def is_path_relative(self) -> bool:
        return self.field_code_cache.has_switch(self.__is_path_relative_switch)

    @is_path_relative.setter
    def is_path_relative(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__is_path_relative_switch, value)