from __future__ import annotations
from typing import cast, overload

from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.drawing import drknowncolors
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype import DmlColorType
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    drknowncolors = _lazy_import(globals(), 'drknowncolors', 'aspose.foundation.drawing', 'drknowncolors')
    DmlColorType = _lazy_import(globals(), 'DmlColorType', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype', 'DmlColorType')


class DmlPresetColor(DmlColor):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, value: str, /) -> None: ...
    def __init__(self, value: str = ..., /) -> None:
        super().__init__()
        self.__value: str = "" if value is ... else value

    def clone(self) -> DmlColor:
        result = DmlPresetColor()
        result.value = self.value
        self.copy_color_modifiers_to(result)
        return result

    @property
    def color_type(self) -> DmlColorType:
        return DmlColorType.PresetColor

    def create_unmodified_color(self, themeProvider: IThemeProvider) -> DrColor:
        return drknowncolors.from_name(self.value)

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False
        value = cast(DmlPresetColor, obj)
        return value.value == self.value

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        result = super().get_hash_code()
        result ^= hash(self.value)
        return result

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def is_empty(self) -> bool:
        return not stringutil.has_chars(self.__value)

    @property
    def value(self) -> str:
        return self.__value

    @value.setter
    def value(self, value: str) -> None:
        self.__value = value