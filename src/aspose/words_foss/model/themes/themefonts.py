from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.fonts.fontinfo import FontInfo
    from aspose.words_foss.model.themes.themesupplementalfont import ThemeSupplementalFont
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    FontInfo = _lazy_import(globals(), 'FontInfo', 'aspose.words_foss.model.fonts.fontinfo', 'FontInfo')


class ThemeFonts:
    def __init__(self) -> None:
        self.ComplexScriptFontInfo: FontInfo = None
        self.EastAsianFontInfo: FontInfo = None
        self.LatinFontInfo: FontInfo = None
        self.__is_modified: bool = False
        self.__supplemental_fonts: dict[str, ThemeSupplementalFont] = {}

    def clone(self) -> ThemeFonts:
        lhs = copy.copy(self)

        if self.ComplexScriptFontInfo is not None:
            lhs.ComplexScriptFontInfo = self.ComplexScriptFontInfo.clone()

        if self.EastAsianFontInfo is not None:
            lhs.EastAsianFontInfo = self.EastAsianFontInfo.clone()

        if self.LatinFontInfo is not None:
            lhs.LatinFontInfo = self.LatinFontInfo.clone()

        lhs.__supplemental_fonts = {}
        for key, value in self.__supplemental_fonts.items():
            lhs.__supplemental_fonts[key] = value.clone()

        return lhs

    @property
    def complex_script(self) -> str:
        return self.ComplexScriptFontInfo.name if self.ComplexScriptFontInfo is not None else ""

    @complex_script.setter
    def complex_script(self, value: str) -> None:
        if value == self.complex_script:
            return

        self.ComplexScriptFontInfo = FontInfo(value) if stringutil.has_chars(value) else None
        self.__is_modified = True

    @property
    def east_asian(self) -> str:
        return self.EastAsianFontInfo.name if self.EastAsianFontInfo is not None else ""

    @east_asian.setter
    def east_asian(self, value: str) -> None:
        if value == self.east_asian:
            return

        self.EastAsianFontInfo = FontInfo(value) if stringutil.has_chars(value) else None
        self.__is_modified = True

    @property
    def is_modified(self) -> bool:
        return self.__is_modified

    @property
    def latin(self) -> str:
        return self.LatinFontInfo.name if self.LatinFontInfo is not None else ""

    @latin.setter
    def latin(self, value: str) -> None:
        if value == self.latin:
            return

        self.LatinFontInfo = FontInfo(value) if stringutil.has_chars(value) else None
        self.__is_modified = True

    @property
    def supplemental_fonts(self) -> dict[str, ThemeSupplementalFont]:
        return self.__supplemental_fonts