from __future__ import annotations

import copy
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr
from aspose.words_foss.model.formatting.intern.internablecomplexattr import InternableComplexAttr
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.fonts import fontutil
    from aspose.foundation.fonts.ifontprovider import IFontProvider
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.fonts.fontinfo import FontInfo
    from aspose.words_foss.model.drawing.core.dml.themes import themefontconverter
    from aspose.words_foss.model.themes.themefont import ThemeFont
    from aspose.words_foss.model.drawing.core.dml.themes.themefontcore import ThemeFontCore
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    fontutil = _lazy_import(globals(), 'fontutil', 'aspose.foundation.fonts', 'fontutil')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    FontInfo = _lazy_import(globals(), 'FontInfo', 'aspose.words_foss.model.fonts.fontinfo', 'FontInfo')
    themefontconverter = _lazy_import(globals(), 'themefontconverter', 'aspose.words_foss.model.drawing.core.dml.themes', 'themefontconverter')
    ThemeFont = _lazy_import(globals(), 'ThemeFont', 'aspose.words_foss.model.themes.themefont', 'ThemeFont')
    ThemeFontCore = _lazy_import(globals(), 'ThemeFontCore', 'aspose.words_foss.model.drawing.core.dml.themes.themefontcore', 'ThemeFontCore')

if TYPE_CHECKING:
    from aspose.words_foss.model.themes.theme import Theme


class ComplexFontName(InternableComplexAttr, IComplexAttr):
    @overload
    def __init__(self, name: str, /) -> None: ...

    @overload
    def __init__(self, themeFontCore: ThemeFontCore, /) -> None: ...

    def __init__(self, name: str | ThemeFontCore, /) -> None:
        super().__init__()
        self.__name = None
        self.__theme_font_core = ThemeFontCore.None_
        if isinstance(name, ThemeFontCore):
            self.__theme_font_core = name
        else:
            if not stringutil.has_chars(name):
                raise InvalidOperationException("Empty name.")
            self.__name = name

    def deep_clone_complex_attr(self) -> IComplexAttr:
        return copy.copy(self)

    @overload
    def equals(self, obj: object, /) -> bool: ...

    @overload
    def equals(a: ComplexFontName, b: ComplexFontName, /) -> bool: ...

    def equals(self, obj: object | ComplexFontName, b: ComplexFontName = ..., /) -> bool:
        first = self
        second = obj
        if first is second:
            return True
        if first is None or second is None:
            return False
        if not isinstance(first, ComplexFontName) or not isinstance(second, ComplexFontName):
            return False
        if first.__name is None or second.__name is None:
            names_equal = first.__name is None and second.__name is None
        else:
            folded_first = "".join(c.upper() if len(c.upper()) == 1 else c for c in first.__name)
            folded_second = "".join(c.upper() if len(c.upper()) == 1 else c for c in second.__name)
            names_equal = folded_first == folded_second
        return names_equal and first.__theme_font_core == second.__theme_font_core

    @staticmethod
    def from_name(name: str) -> ComplexFontName:
        # WORDSNET-23252 Seems Word always truncates too long font name.
        units = name.encode("utf-16-le", "surrogatepass")
        if len(units) // 2 > FontInfo.MaxFontNameLength:
            name = units[: 2 * FontInfo.MaxFontNameLength].decode("utf-16-le", "surrogatepass")
        return ComplexFontName(name)

    @overload
    @staticmethod
    def from_theme(themeFont: ThemeFontCore, /) -> ComplexFontName: ...

    @overload
    @staticmethod
    def from_theme(themeFont: ThemeFont, regionMask: ThemeFontCore, /) -> ComplexFontName: ...

    @staticmethod
    def from_theme(themeFont: ThemeFontCore | ThemeFont, regionMask: ThemeFontCore = ..., /) -> ComplexFontName:
        if regionMask is ...:
            return ComplexFontName(themeFont)
        return ComplexFontName(ComplexFontName.to_theme_font_core(themeFont) | regionMask)

    def get_hash_code(self) -> int:
        name = None
        if self.__name is not None:
            name = "".join(c.upper() if len(c.upper()) == 1 else c for c in self.__name)
        return hash((name, int(self.__theme_font_core)))

    @staticmethod
    def is_asian_font(fontProvider: IFontProvider, fontName: ComplexFontName) -> bool:
        result = False
        if fontName is not None:
            if fontName.is_theme_font:
                result = (fontName.theme_font_core & ThemeFontCore.RegionMask) == ThemeFontCore.EastAsia
            else:
                result = fontutil.is_asian_font(fontProvider, fontName.name)
        return result

    @property
    def is_inherited_complex_attr(self) -> bool:
        return False

    @property
    def is_theme_font(self) -> bool:
        return (self.__theme_font_core != ThemeFontCore.None_) and not stringutil.has_chars(self.__name)

    @property
    def name(self) -> str:
        if self.is_theme_font:
            raise InvalidOperationException("Inaccessible because font is defined by theme font.")
        return self.__name

    @overload
    def resolve(self, theme: "Theme", /) -> str: ...

    @overload
    def resolve(fontNameObject: object, theme: "Theme", /) -> str: ...

    @overload
    def resolve(fontNameObject: object, theme: "Theme", defaultFontName: str, /) -> str: ...

    @overload
    def resolve(fontNameObject: object, theme: "Theme", defaultFontName: str, themeDefaultFontName: str, /) -> str: ...

    def resolve(self, theme: "Theme | object", theme_2: "Theme" = ..., defaultFontName: str = ..., themeDefaultFontName: str = ..., /) -> str:
        from aspose.words_foss.model.text.runpr import RunPr

        # The instance form resolves `this`; the static form resolves its first argument.
        # Both are the same call in C#, so both resolve `self`.
        if self is None:
            return None
        # Positional binding: the static 3-argument form lands its default in theme_2,
        # and the static 4-argument form lands its theme default in defaultFontName.
        if theme_2 is ...:
            default_font_name = RunPr.default_name_ascii()
        else:
            default_font_name = theme_2
        if defaultFontName is ...:
            theme_default_font_name = RunPr.default_name_ascii()
        else:
            theme_default_font_name = defaultFontName
        font_name = self
        if not font_name.is_theme_font:
            return font_name.name
        if theme is None:
            return theme_default_font_name
        resolved_name = theme.get_font_name(font_name.theme_font_core)
        return resolved_name if stringutil.has_chars(resolved_name) else default_font_name

    @property
    def theme_font(self) -> ThemeFont:
        if self.is_theme_font:
            return ComplexFontName.to_theme_font(self.theme_font_core)
        return ThemeFont.None_

    @property
    def theme_font_core(self) -> ThemeFontCore:
        if not self.is_theme_font:
            raise InvalidOperationException("Inaccessible because font is defined by font name.")
        return self.__theme_font_core

    def to_string(self) -> str:
        if self.is_theme_font:
            return themefontconverter.to_string(self.__theme_font_core)
        return self.__name

    @staticmethod
    def to_theme_font(themeFontCore: ThemeFontCore) -> ThemeFont:
        if themeFontCore in (
            ThemeFontCore.MajorAscii,
            ThemeFontCore.MajorBidi,
            ThemeFontCore.MajorEastAsia,
            ThemeFontCore.MajorHAnsi,
        ):
            return ThemeFont.Major
        if themeFontCore in (
            ThemeFontCore.MinorAscii,
            ThemeFontCore.MinorBidi,
            ThemeFontCore.MinorEastAsia,
            ThemeFontCore.MinorHAnsi,
        ):
            return ThemeFont.Minor
        if themeFontCore == ThemeFontCore.None_:
            return ThemeFont.None_
        raise ArgumentOutOfRangeException("themeFontCore")

    @staticmethod
    def to_theme_font_core(themeFont: ThemeFont) -> ThemeFontCore:
        if themeFont == ThemeFont.Major:
            return ThemeFontCore.Major
        if themeFont == ThemeFont.Minor:
            return ThemeFontCore.Minor
        raise ArgumentOutOfRangeException("themeFont")

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    def __str__(self) -> str:
        return self.to_string()