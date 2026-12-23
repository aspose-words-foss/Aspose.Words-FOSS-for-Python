from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.fonts.ifontprovider import IFontProvider
    from aspose.foundation.fonts.truetype.ttfont import TTFont
    from aspose.foundation.skia.system.drawing.fontstyle import FontStyle
else:
    FontStyle = _lazy_import(globals(), 'FontStyle', 'aspose.foundation.skia.system.drawing.fontstyle', 'FontStyle')


class HtmlCachedFont:
    __no_break_space: int = 0xA0

    def __init__(self, fontProvider: IFontProvider, familyName: str) -> None:
        # We fetch fonts only to check glyph availability, so it is OK to use the regular font style here.
        # We do not expect fonts that differ just in style to contain different sets of glyphs.
        self.__bmp_glyph_availability_cache: list[int] = [0] * 0x10000
        self.__font: TTFont = fontProvider.get_tt_font(familyName, FontStyle.Regular)
        self.__is_symbol_font: bool = familyName == "Symbol"

    def font_has_glyph_for(self, utf32Char: int) -> bool:
        # WORDSNET-13609 Replace font for 'no-break space' characters (U+00A0) in 'Symbol' so that they
        # will not become visible in Word.
        if self.__is_symbol_font and (utf32Char == self.__no_break_space):
            return False

        # WORDSNET-23599 Use the U+0020 `Space` character instead of U+2002 'En Space' and U+2003 'Em Space'
        # when checking for glyph availability. Mimic MS Word behavior.
        if (utf32Char == 0x2002) or (utf32Char == 0x2003):
            utf32Char = 0x20

        # 1. Control characters have a special meaning, and we skip them during checks (pretend that every font
        #    contains glyphs for control characters).
        # 2. If the font is not installed (is null), we cannot get its glyphs. In this case, we act as if the font
        #    contained all required glyphs thus effectively ignoring unknown fonts.
        # 3. Try to find glyph in Private Use Area.
        # WORDSNET-14917 We turn off AW's character replacements because they aren't suitable for HTML import.
        return (
            self.is_control_character(utf32Char)
            or (self.__font is None)
            or self.__font.glyphs.contains_char_code(utf32Char, False)
            or self.is_glyph_mapped_to_private_use_area(utf32Char)
        )

    def get_fallback_font_name(self, utf32Char: int, fontProvider: IFontProvider) -> str:

        # WORDSNET-13609 Replace font for 'no-break space' characters (U+00A0) in 'Symbol' so that they will
        # not become visible in Word.
        if self.__is_symbol_font and (utf32Char == self.__no_break_space):
            return "Times New Roman"

        # WORDSNET-14917 We turn off AW's character replacements because they aren't suitable for HTML import.
        fallback_font = fontProvider.get_fallback_font(self.__font, utf32Char, False)
        return fallback_font.family_name if fallback_font is not None else None

    def has_glyph_for(self, utf32Char: int) -> bool:
        # SPEED. Glyph availability for the Basic Multilingual Plane (BMP) is cached in order to speed up repeated
        # checks. WORDSNET-28606 We used to check and cache all BMP characters in advance but this proved to be
        # slow. Now we check and cache only BMP characters that really appear in the source document.
        cache = self.__bmp_glyph_availability_cache
        if utf32Char < len(cache):
            if utf32Char < 0:
                raise IndexError("Index was outside the bounds of the array.")
            cached_result = cache[utf32Char]
            if cached_result == 0:
                cached_result = 1 if self.font_has_glyph_for(utf32Char) else -1
                cache[utf32Char] = cached_result
            return cached_result > 0

        # We do not cache glyph availability for Supplementary Planes, because they are uncommon and doing so would
        # waste a lot of memory.
        return self.font_has_glyph_for(utf32Char)

    @staticmethod
    def is_control_character(utf32Char: int) -> bool:
        return (0x00 <= utf32Char <= 0x1F) or (0x80 <= utf32Char <= 0x9F)

    def is_glyph_mapped_to_private_use_area(self, utf32Char: int) -> bool:
        if not self.__font.is_symbolic:
            return False

        if (utf32Char < 0x20) or (utf32Char > 0xFF):
            return False

        return self.__font.glyphs.contains_char_code(0xF000 + utf32Char, False)