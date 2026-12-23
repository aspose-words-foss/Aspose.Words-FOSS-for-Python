from __future__ import annotations

import copy
import threading

from aspose.foundation.base.language import Language
from aspose.words_foss.model.themes.effectstyle import EffectStyle
from aspose.words_foss.model.drawing.core.dml.idmlextensionlistsource import IDmlExtensionListSource
from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
from aspose.words_foss.model.themes.theme_partial_part_1 import Theme_partial_part_1
from aspose.words_foss.model.themes.themecolor import ThemeColor
from aspose.words_foss.model.settings.themefontlanguages import ThemeFontLanguages
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import languageonly
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.themes.formatscheme import FormatScheme
    from aspose.words_foss.model.themes.themecolors import ThemeColors
    from aspose.words_foss.model.themes.themefonts import ThemeFonts
    from aspose.words_foss.model.themes.themeobjectdefaults import ThemeObjectDefaults
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    languageonly = _lazy_import(globals(), 'languageonly', 'aspose.foundation.base', 'languageonly')
    DmlExtensionListSource = _lazy_import(globals(), 'DmlExtensionListSource', 'aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource', 'DmlExtensionListSource')
    FormatScheme = _lazy_import(globals(), 'FormatScheme', 'aspose.words_foss.model.themes.formatscheme', 'FormatScheme')
    ThemeColors = _lazy_import(globals(), 'ThemeColors', 'aspose.words_foss.model.themes.themecolors', 'ThemeColors')


class Theme(Theme_partial_part_1, IThemeProvider, IDmlExtensionListSource):
    __default_theme: Theme = None
    __default_theme_sync_root: threading.RLock = threading.RLock()

    def __init__(self) -> None:
        self.__color_scheme: ThemeColors = None
        self.__font_scheme_name: str = None
        self.__format_scheme: FormatScheme = None
        self.__major_fonts: ThemeFonts = None
        self.__minor_fonts: ThemeFonts = None
        self.__name: str = None
        self.__related_parts: dict[str, OpcPackagePart] = {}
        self.__object_defaults: ThemeObjectDefaults = None
        self.__extensions: StringToObjDictionary[DmlExtension] = None
        self.__theme_font_languages: ThemeFontLanguages = None
        self.__theme_part: OpcPackagePart = None
        self.__document: 'Document' = None
        self.__theme_namespace: str = None

    def attach(self, document: 'Document') -> None:
        self.__document = document
        if self.__color_scheme is not None and self.__color_scheme.is_modified:
            self.update_document()

    def clone(self) -> Theme:
        lhs = copy.copy(self)
        lhs.set_theme_part(self.theme_part.clone(), self.__theme_namespace)

        if self.__color_scheme is not None:
            lhs.__color_scheme = self.__color_scheme.clone()
            lhs.__color_scheme.set_theme(lhs)

        if self.__format_scheme is not None:
            lhs.__format_scheme = self.__format_scheme.clone()

        if self.__major_fonts is not None:
            lhs.__major_fonts = self.__major_fonts.clone()

        if self.__minor_fonts is not None:
            lhs.__minor_fonts = self.__minor_fonts.clone()

        if self.__related_parts is not None:
            lhs.__related_parts = {}
            for key, value in self.__related_parts.items():
                lhs.__related_parts[key] = value.clone()

        if self.__theme_font_languages is not None:
            lhs.__theme_font_languages = self.__theme_font_languages.clone()

        lhs.__extensions = DmlExtensionListSource.clone_extensions(self.__extensions)

        return lhs

    @property
    def color_scheme(self) -> ThemeColors:
        if self.__color_scheme is None:
            self.__color_scheme = ThemeColors(self)
        return self.__color_scheme

    @property
    def colors(self) -> ThemeColors:
        return self.__color_scheme

    @property
    def extensions(self) -> StringToObjDictionary[DmlExtension]:
        return self.__extensions

    @extensions.setter
    def extensions(self, value: StringToObjDictionary[DmlExtension]) -> None:
        self.__extensions = value

    @property
    def font_scheme_name(self) -> str:
        return self.__font_scheme_name

    @font_scheme_name.setter
    def font_scheme_name(self, value: str) -> None:
        self.__font_scheme_name = value

    @property
    def format_scheme(self) -> FormatScheme:
        if self.__format_scheme is None:
            self.__format_scheme = FormatScheme()
        return self.__format_scheme

    @format_scheme.setter
    def format_scheme(self, value: FormatScheme) -> None:
        self.__format_scheme = value

    def get_background_fill_style(self, index: int) -> DmlFill:
        # We return a clone to protect original fill from modification
        return self.format_scheme.get_background_fill_style(index).clone()

    def get_effect_style(self, index: int) -> EffectStyle:
        # We return a clone to protect original line from modification
        return self.format_scheme.get_effect_style(index).clone()

    def get_fill_style(self, index: int) -> DmlFill:
        # We return a clone to protect original fill from modification
        return self.format_scheme.get_fill_style(index).clone()

    def get_line_style(self, index: int) -> 'DmlOutline':
        # We return a clone to protect original line from modification
        return self.format_scheme.get_line_style(index).clone()

    def get_theme_color(self, color: ThemeColor) -> DmlColor:
        # We return a clone to protect original color from modification
        dml_color = self.color_scheme.get_color(color)
        return None if dml_color is None else dml_color.clone()

    @property
    def is_modified(self) -> bool:
        return ((self.__major_fonts is not None and self.__major_fonts.is_modified)
                or (self.__minor_fonts is not None and self.__minor_fonts.is_modified)
                or (self.__color_scheme is not None and self.__color_scheme.is_modified))

    @staticmethod
    def language_to_script(lang: Language) -> str:
        key = int(lang) & 0x00FF
        if key == languageonly.Chinese:
            # WORDSNET-15818 Resolve either to 'Traditional' or to 'Simplified' Chinese script
            # depending on the country code.
            return "Hant" if Theme.uses_traditional_chinese_script(lang) else "Hans"
        scripts = {
            languageonly.Japanese: "Jpan",
            languageonly.Korean: "Hang",
            languageonly.Arabic: "Arab",
            languageonly.Hebrew: "Hebr",
            languageonly.Thai: "Thai",
            languageonly.Ethiopian: "Ethi",
            languageonly.Bengali: "Beng",
            languageonly.Gujarati: "Gujr",
            languageonly.Khmer: "Khmr",
            languageonly.Kannada: "Knda",
            languageonly.Punjabi: "Guru",
            languageonly.Inuktitut: "Cans",
            languageonly.Cherokee: "Cher",
            languageonly.Yi: "Yiii",
            languageonly.Tibetan: "Tibt",
            languageonly.Divehi: "Thaa",
            languageonly.Devangari: "Deva",
            languageonly.Telugu: "Telu",
            languageonly.Tamil: "Taml",
            languageonly.Syriac: "Syrc",
            languageonly.Oriya: "Orya",
            languageonly.Malayalam: "Mlym",
            languageonly.Lao: "Laoo",
            languageonly.Sinhalese: "Sing",
            languageonly.Mongolian: "Mong",
            languageonly.Vietnamese: "Viet",
            languageonly.Hindi: "Deva",
        }
        # No idea how to handle the "Uigh" value; it has no code here, so None.
        return scripts.get(key)

    @property
    def major_fonts(self) -> ThemeFonts:
        return self.__major_fonts

    @property
    def minor_fonts(self) -> ThemeFonts:
        return self.__minor_fonts

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value

    @property
    def object_defaults(self) -> ThemeObjectDefaults:
        return self.__object_defaults

    @object_defaults.setter
    def object_defaults(self, value: ThemeObjectDefaults) -> None:
        self.__object_defaults = value

    def on_change(self) -> None:
        self.update_document()

    @property
    def related_parts(self) -> dict[str, OpcPackagePart]:
        return self.__related_parts

    @related_parts.setter
    def related_parts(self, value: dict[str, OpcPackagePart]) -> None:
        self.__related_parts = value

    def set_major_fonts(self, majorFonts: ThemeFonts) -> None:
        self.__major_fonts = majorFonts

    def set_minor_fonts(self, minorFonts: ThemeFonts) -> None:
        self.__minor_fonts = minorFonts

    def set_theme_part(self, value: OpcPackagePart, themeNamespace: str) -> None:
        self.__theme_part = value
        self.__theme_namespace = themeNamespace

    @staticmethod
    def theme_colors_equals(a: Theme, b: Theme) -> bool:
        if a is b:
            return True

        if argumentutil.one_is_null(a, b):
            return False

        if not a.color_scheme.accent_3.equals(b.color_scheme.accent_3):
            return False

        return True

    @property
    def theme_font_languages(self) -> ThemeFontLanguages:
        return self.__theme_font_languages

    @theme_font_languages.setter
    def theme_font_languages(self, value: ThemeFontLanguages) -> None:
        self.__theme_font_languages = value

    @property
    def theme_part(self) -> OpcPackagePart:
        return self.__theme_part

    def update_document(self) -> None:
        if self.__document is not None:
            from aspose.words_foss.model.themes import themecolorupdater
            themecolorupdater.update(self.__document)

    @staticmethod
    def uses_traditional_chinese_script(lang: Language) -> bool:
        return (lang == Language.ChineseHongKong
                or lang == Language.ChineseTaiwan
                or lang == Language.ChineseMacao)