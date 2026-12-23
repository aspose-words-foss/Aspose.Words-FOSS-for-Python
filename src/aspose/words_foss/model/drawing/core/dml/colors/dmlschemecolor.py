from __future__ import annotations
from typing import overload

from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
from aspose.words_foss.model.drawing.core.dml.colors.dmlhexrgbcolor import DmlHexRgbColor
from aspose.words_foss.model.themes.themecolor import ThemeColor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype import DmlColorType
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
else:
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    DmlColorType = _lazy_import(globals(), 'DmlColorType', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype', 'DmlColorType')


class DmlSchemeColor(DmlColor):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, value: ThemeColor, /) -> None: ...
    def __init__(self, value: ThemeColor = ..., /) -> None:
        super().__init__()
        self.__value: ThemeColor = ThemeColor(0) if value is ... else value

    def clone(self) -> DmlColor:
        result = DmlSchemeColor(self.value)
        self.copy_color_modifiers_to(result)
        return result

    @property
    def color_type(self) -> DmlColorType:
        return DmlColorType.SchemeColor

    def create_unmodified_color(self, themeProvider: IThemeProvider) -> DrColor:
        if themeProvider is None:
            return DrColor.Empty
        theme_color = themeProvider.get_theme_color(self.value)
        return theme_color.create_dr_color(themeProvider, None)

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False
        other: DmlSchemeColor = obj
        return other.value == self.value

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        hash_code = super().get_hash_code()
        hash_code ^= hash(self.value)
        return hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()

    def resolve(self, themeProvider: IThemeProvider) -> DmlHexRgbColor:
        dr_color = self.create_unmodified_color(themeProvider)
        dml_hex_rgb_color = DmlHexRgbColor.from_dr_color(dr_color)
        self.copy_color_modifiers_to(dml_hex_rgb_color)
        return dml_hex_rgb_color

    @property
    def value(self) -> ThemeColor:
        return self.__value

    @value.setter
    def value(self, value: ThemeColor) -> None:
        self.__value = value