from __future__ import annotations

from typing import overload

from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype import DmlColorType
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    DmlColorType = _lazy_import(globals(), 'DmlColorType', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype', 'DmlColorType')


class DmlHexRgbColor(DmlColor):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, value: str, /) -> None: ...
    def __init__(self, value: str = ..., /) -> None:
        super().__init__()
        self.__value: str = ""
        self.__color_index: str = None
        if value is not Ellipsis:
            self.value = value

    def clone(self) -> DmlColor:
        result = DmlHexRgbColor()
        result.value = self.value
        result.__color_index = self.__color_index
        self.copy_color_modifiers_to(result)
        return result

    @property
    def color_index(self) -> str:
        return self.__color_index

    @color_index.setter
    def color_index(self, value: str) -> None:
        self.__color_index = value

    @property
    def color_type(self) -> DmlColorType:
        return DmlColorType.HexRgbColor

    def create_unmodified_color(self, themeProvider: IThemeProvider) -> DrColor:
        if self.is_empty:
            return DrColor.Empty
        return DmlHexRgbColor.read_hex_color(self.value)

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False
        value: DmlHexRgbColor = obj
        return value.value == self.value

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    @staticmethod
    def from_dr_color(drColor: DrColor) -> DmlHexRgbColor:
        result = DmlHexRgbColor()
        result.value = formatterpal.int_to_str_x_8(drColor.to_argb())[2:]
        return result

    def get_hash_code(self) -> int:
        result = super().get_hash_code()
        result ^= hash(self.value)
        return result

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def is_empty(self) -> bool:
        return not stringutil.has_chars(self.__value)

    @staticmethod
    def read_hex_color(value: str) -> DrColor:
        # unchecked((int)0xff000000)
        argb = formatterpal.parse_hex(value) | -16777216
        return DrColor(argb)

    def to_string(self) -> str:
        text = "" if self.value is None else str(self.value)
        return "0x" + text

    def __str__(self) -> str:
        return self.to_string()

    @property
    def value(self) -> str:
        return self.__value

    @value.setter
    def value(self, value: str) -> None:
        self.__value = value