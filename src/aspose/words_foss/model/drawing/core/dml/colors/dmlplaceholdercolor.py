from __future__ import annotations

from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype import DmlColorType
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
else:
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    DmlColorType = _lazy_import(globals(), 'DmlColorType', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype', 'DmlColorType')


class DmlPlaceholderColor(DmlColor):
    def __init__(self) -> None:
        self.__style_color: DmlColor | None = None
        super().__init__()

    def apply_style_color(self, styleColor: DmlColor) -> None:
        self.style_color = styleColor

    def clone(self) -> DmlColor:
        result = DmlPlaceholderColor()
        if self.style_color is not None:
            result.style_color = self.style_color.clone()
        self.copy_color_modifiers_to(result)
        return result

    @property
    def color_type(self) -> DmlColorType:
        return DmlColorType.PlaceholderColor

    def create_unmodified_color(self, themeProvider: IThemeProvider) -> DrColor:
        if self.style_color is not None:
            return self.style_color.create_dr_color(themeProvider, None)
        else:
            return DrColor.Empty

    @property
    def is_empty(self) -> bool:
        return self.__style_color is None

    @property
    def style_color(self) -> DmlColor:
        return self.__style_color

    @style_color.setter
    def style_color(self, value: DmlColor) -> None:
        self.__style_color = value