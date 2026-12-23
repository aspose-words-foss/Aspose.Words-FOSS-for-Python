from __future__ import annotations

import copy
from typing import overload

from aspose.words_foss.model.drawing.core.dml.themes import themecolorconverter
from aspose.words_foss.model.drawing.core.dml.colors.dmlhexrgbcolor import DmlHexRgbColor
from dotnet.drawing import Color
from aspose.words_foss.model.themes.themecolor import ThemeColor
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider


class ThemeColors:
    AllThemeColors: list[ThemeColor] = [
        ThemeColor.Dark1, ThemeColor.Light1, ThemeColor.Dark2, ThemeColor.Light2,
        ThemeColor.Accent1, ThemeColor.Accent2, ThemeColor.Accent3, ThemeColor.Accent4, ThemeColor.Accent5, ThemeColor.Accent6,
        ThemeColor.Background1, ThemeColor.Background2,
        ThemeColor.Hyperlink, ThemeColor.FollowedHyperlink,
        ThemeColor.Text1, ThemeColor.Text2,
    ]
    __theme_color_count: int = 17

    def __init__(self, theme: IThemeProvider) -> None:
        self.__is_modified: bool = False
        self.__colors: list[DmlColor] = [None] * ThemeColors.__theme_color_count
        self.__name: str = None
        self.__theme: IThemeProvider = theme

    @property
    def accent_1(self) -> Color:
        return self.get_native_color(ThemeColor.Accent1)

    @accent_1.setter
    def accent_1(self, value: Color) -> None:
        self.set_native_color(ThemeColor.Accent1, value)

    @property
    def accent_2(self) -> Color:
        return self.get_native_color(ThemeColor.Accent2)

    @accent_2.setter
    def accent_2(self, value: Color) -> None:
        self.set_native_color(ThemeColor.Accent2, value)

    @property
    def accent_3(self) -> Color:
        return self.get_native_color(ThemeColor.Accent3)

    @accent_3.setter
    def accent_3(self, value: Color) -> None:
        self.set_native_color(ThemeColor.Accent3, value)

    @property
    def accent_4(self) -> Color:
        return self.get_native_color(ThemeColor.Accent4)

    @accent_4.setter
    def accent_4(self, value: Color) -> None:
        self.set_native_color(ThemeColor.Accent4, value)

    @property
    def accent_5(self) -> Color:
        return self.get_native_color(ThemeColor.Accent5)

    @accent_5.setter
    def accent_5(self, value: Color) -> None:
        self.set_native_color(ThemeColor.Accent5, value)

    @property
    def accent_6(self) -> Color:
        return self.get_native_color(ThemeColor.Accent6)

    @accent_6.setter
    def accent_6(self, value: Color) -> None:
        self.set_native_color(ThemeColor.Accent6, value)

    def add_color(self, color: DmlColor, colorName: ThemeColor) -> None:
        index = int(colorName)
        if not 0 <= index < ThemeColors.__theme_color_count:
            raise IndexError("Index was outside the bounds of the array.")
        self.__colors[index] = color

    @property
    def are_all_colors_set(self) -> bool:
        for theme_color in ThemeColors.AllThemeColors:
            if self.get_color(theme_color) is None:
                return False
        return True

    def clone(self) -> ThemeColors:
        lhs = copy.copy(self)
        lhs.__colors = [None] * ThemeColors.__theme_color_count
        for i in range(ThemeColors.__theme_color_count):
            if self.__colors[i] is not None:
                lhs.__colors[i] = self.__colors[i].clone()
        return lhs

    @property
    def dark_1(self) -> Color:
        return self.get_native_color(ThemeColor.Dark1)

    @dark_1.setter
    def dark_1(self, value: Color) -> None:
        self.set_native_color(ThemeColor.Dark1, value)

    @property
    def dark_2(self) -> Color:
        return self.get_native_color(ThemeColor.Dark2)

    @dark_2.setter
    def dark_2(self, value: Color) -> None:
        self.set_native_color(ThemeColor.Dark2, value)

    @property
    def followed_hyperlink(self) -> Color:
        return self.get_native_color(ThemeColor.FollowedHyperlink)

    @followed_hyperlink.setter
    def followed_hyperlink(self, value: Color) -> None:
        self.set_native_color(ThemeColor.FollowedHyperlink, value)

    @overload
    def get_color(self, colorName: ThemeColor, /) -> DmlColor: ...
    @overload
    def get_color(self, themeColorStr: str, /) -> DmlColor: ...
    def get_color(self, colorName: ThemeColor | str, /) -> DmlColor:
        if isinstance(colorName, str):
            return self.get_color(themecolorconverter.from_string(colorName))
        colorName = ThemeColors.map_colors(colorName)
        index = int(colorName)
        if not 0 <= index < ThemeColors.__theme_color_count:
            raise IndexError("Index was outside the bounds of the array.")
        return self.__colors[index]

    def get_native_color(self, colorIndex: ThemeColor) -> Color:
        dml_color = self.get_color(colorIndex)
        if dml_color is None:
            return Color.empty
        return dml_color.create_dr_color(self.__theme, None).to_native_color()

    @property
    def hyperlink(self) -> Color:
        return self.get_native_color(ThemeColor.Hyperlink)

    @hyperlink.setter
    def hyperlink(self, value: Color) -> None:
        self.set_native_color(ThemeColor.Hyperlink, value)

    @property
    def is_modified(self) -> bool:
        return self.__is_modified

    @property
    def light_1(self) -> Color:
        return self.get_native_color(ThemeColor.Light1)

    @light_1.setter
    def light_1(self, value: Color) -> None:
        self.set_native_color(ThemeColor.Light1, value)

    @property
    def light_2(self) -> Color:
        return self.get_native_color(ThemeColor.Light2)

    @light_2.setter
    def light_2(self, value: Color) -> None:
        self.set_native_color(ThemeColor.Light2, value)

    @staticmethod
    def map_colors(color: ThemeColor) -> ThemeColor:
        if color == ThemeColor.Text1:
            return ThemeColor.Dark1
        if color == ThemeColor.Text2:
            return ThemeColor.Dark2
        if color == ThemeColor.Background1:
            return ThemeColor.Light1
        if color == ThemeColor.Background2:
            return ThemeColor.Light2
        return color

    @property
    def name(self) -> str:
        if self.__name is None:
            self.__name = ""
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value

    def set_native_color(self, colorIndex: ThemeColor, color: Color) -> None:
        new_dml_color = DmlHexRgbColor(f"{color.r:02x}{color.g:02x}{color.b:02x}")
        self.add_color(new_dml_color, colorIndex)
        self.__is_modified = True
        # WORDSNET-15915 Update document immediately.
        self.__theme.on_change()

    def set_theme(self, theme: IThemeProvider) -> None:
        self.__theme = theme

    accent1 = accent_1
    accent2 = accent_2
    accent3 = accent_3
    accent4 = accent_4
    accent5 = accent_5
    accent6 = accent_6
    dark1 = dark_1
    dark2 = dark_2
    light1 = light_1
    light2 = light_2
