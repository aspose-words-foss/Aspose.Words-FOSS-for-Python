from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
from aspose.words_foss.model.drawing.core.dml.colors.dmlhexrgbcolor import DmlHexRgbColor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype import DmlColorType
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    DmlColorType = _lazy_import(globals(), 'DmlColorType', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype', 'DmlColorType')


class DmlSystemColor(DmlColor):
    def __init__(self) -> None:
        super().__init__()
        self.__last_color: str | None = None
        self.__value: str = ""

    def clone(self) -> DmlColor:
        result = DmlSystemColor()
        result.value = self.value
        result.last_color = self.last_color
        self.copy_color_modifiers_to(result)
        return result

    @property
    def color_type(self) -> DmlColorType:
        return DmlColorType.SystemColor

    def create_unmodified_color(self, themeProvider: IThemeProvider) -> DrColor:
        # WORDSNET-6840 Word uses actual system color value if possible.
        result_color = DrColor.get_system_color(self.value)

        if result_color == DrColor.Empty:
            # If color is not found or not supported use LastColor.
            result_color = (
                DmlHexRgbColor.read_hex_color(self.last_color)
                if len(self.last_color) > 0
                else DrColor.Empty
            )

        return result_color

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False

        value: DmlSystemColor = obj  # type: ignore[assignment]

        return value.value == self.value

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        hash_code = super().get_hash_code()
        hash_code ^= hash(self.value)
        return hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def is_empty(self) -> bool:
        return not stringutil.has_chars(self.__value)

    @property
    def last_color(self) -> str:
        if self.__last_color is None:
            self.__last_color = ""
        return self.__last_color

    @last_color.setter
    def last_color(self, value: str) -> None:
        self.__last_color = value

    @property
    def value(self) -> str:
        return self.__value

    @value.setter
    def value(self, value: str) -> None:
        self.__value = value