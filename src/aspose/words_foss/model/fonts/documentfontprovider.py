from __future__ import annotations

import copy
from typing import TYPE_CHECKING, overload

from aspose.foundation.drawing.fonts.idrfontprovider import IDrFontProvider
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.stringtointdictionary import StringToIntDictionary
    from aspose.foundation.common import formatterpal
    from aspose.foundation.drawing.fonts.drfont import DrFont
    from aspose.foundation.fonts.truetype.ttfont import TTFont
    from aspose.foundation.skia.system.drawing.fontstyle import FontStyle
    from aspose.words_foss.model.fonts.fontinfo import FontInfo
    from aspose.words_foss.model.fonts.fontsettings import FontSettings
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    StringToIntDictionary = _lazy_import(globals(), 'StringToIntDictionary', 'aspose.foundation.collections.auto.stringtointdictionary', 'StringToIntDictionary')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DrFont = _lazy_import(globals(), 'DrFont', 'aspose.foundation.drawing.fonts.drfont', 'DrFont')
    TTFont = _lazy_import(globals(), 'TTFont', 'aspose.foundation.fonts.truetype.ttfont', 'TTFont')
    FontStyle = _lazy_import(globals(), 'FontStyle', 'aspose.foundation.skia.system.drawing.fontstyle', 'FontStyle')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document


class DocumentFontProvider(IDrFontProvider):
    def __init__(self, document: "Document") -> None:
        self.__requested_fonts_cache: StringToIntDictionary = StringToIntDictionary()
        self.__document: "Document" = document

    def clone(self) -> DocumentFontProvider:
        return copy.copy(self)

    @overload
    def fetch_dr_font(self, familyName: str, sizePoints: float, style: FontStyle, /) -> DrFont: ...
    @overload
    def fetch_dr_font(self, familyName: str, sizePoints: float, actualStyle: FontStyle, fontFaceStyle: FontStyle, isVertical: bool, /) -> DrFont: ...
    @overload
    def fetch_dr_font(self, familyName: str, sizePoints: float, actualStyle: FontStyle, fontFaceStyle: FontStyle, isVertical: bool, isSmallCaps: bool, isSuperscript: bool, isSubscript: bool, /) -> DrFont: ...
    def fetch_dr_font(self, familyName: str, sizePoints: float, style: FontStyle, fontFaceStyle: FontStyle = ..., isVertical: bool = ..., isSmallCaps: bool = ..., isSuperscript: bool = ..., isSubscript: bool = ..., /) -> DrFont:
        if fontFaceStyle is ...:
            # FetchDrFont(familyName, sizePoints, style) passes style as both styles, not vertical.
            fontFaceStyle = style
            isVertical = False
        if isSmallCaps is ...:
            return DrFont(sizePoints, style, self.fetch_tt_font(familyName, fontFaceStyle), isVertical)
        return DrFont(sizePoints, style, self.fetch_tt_font(familyName, fontFaceStyle), isVertical, isSmallCaps, isSuperscript, isSubscript)

    def fetch_tt_font(self, familyName: str, style: FontStyle) -> TTFont:
        # FOSS: substitution rules were removed. Use the embedded font if present, otherwise
        # the last-resort font so callers always get non-null font data.
        font = self.get_tt_font(familyName, style)
        if font is None:
            return self.settings.get_any_font()
        return font

    @staticmethod
    def get_embedded_font(info: FontInfo, style: FontStyle) -> TTFont:
        # There may be no font info at all.
        if info is None:
            return None

        # First try exact style.
        font = info.get_embedded_font_parsed(style)
        if font is not None:
            return font

        # Then try non-italic style.
        try_style = style & ~FontStyle.Italic
        font = info.get_embedded_font_parsed(try_style)
        if font is not None:
            return font

        # Then try non-bold style.
        try_style = style & ~FontStyle.Bold
        font = info.get_embedded_font_parsed(try_style)
        if font is not None:
            return font

        # Then try regular style.
        font = info.get_embedded_font_parsed(FontStyle.Regular)
        if font is not None:
            return font

        # At last try to get any style.
        return info.get_embedded_font_parsed_any_style()

    def get_fallback_font(self, font: TTFont, charCode: int, useCharacterReplacements: bool) -> TTFont:
        # FOSS: font fallback resolution was removed along with the substitution engine.
        return None

    def get_font_info(self, familyName: str) -> FontInfo:
        for info in self.__document.font_infos:
            if stringutil.equals_ordinal_ignore_case(info.name, familyName):
                return info
        return None

    def get_font_name_for_html(self, fontFamily: str) -> str:
        # FOSS: substitution was removed. Only report a resolved name for fonts that are actually
        # embedded into the document; otherwise return null so the caller keeps the originally
        # requested font family name.
        family_font_style = FontStyle.Regular

        resolved_font = self.get_tt_font(fontFamily, family_font_style)
        if resolved_font is None:
            return None

        # We should use name with which the font was imported from @font-face rule.
        if resolved_font.data.is_embedded:
            return fontFamily

        # Note that by returning "FamilyName" instead of "fontFamily" we "normalize" the font name.
        # For example, both "arial" and "ARIAL" will be resolved to "Arial".
        return resolved_font.family_name

    def get_tt_font(self, familyName: str, style: FontStyle) -> TTFont:
        # FOSS: font substitution and external/system font resolution were removed.
        # Only fonts embedded into the document are resolved to real font data; every other
        # font name is left unresolved (callers fall back to the last-resort font via FetchTTFont).
        if not stringutil.has_chars(familyName):
            return None

        self.register_requested_font(familyName, style)

        return self.get_embedded_font(self.get_font_info(familyName), style)

    def register_requested_font(self, familyName: str, style: FontStyle) -> None:
        # Only for debug purposes.
        requested_font_key = TTFont.build_font_key(familyName, formatterpal.int_to_str(int(style)))

        if not self.requested_fonts_cache.contains_key(requested_font_key):
            self.requested_fonts_cache.add(requested_font_key, int(style))

    @property
    def requested_fonts_cache(self) -> StringToIntDictionary:
        return self.__requested_fonts_cache

    @requested_fonts_cache.setter
    def requested_fonts_cache(self, value: StringToIntDictionary) -> None:
        self.__requested_fonts_cache = value

    @property
    def settings(self) -> FontSettings:
        return self.__document.effective_font_settings