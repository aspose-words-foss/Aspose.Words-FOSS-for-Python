from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.skia.system.drawing.fontstyle import FontStyle
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.foundation.fonts.truetype.ttfont import TTFont
else:
    FontStyle = _lazy_import(globals(), 'FontStyle', 'aspose.foundation.skia.system.drawing.fontstyle', 'FontStyle')
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')


class TTFontFamily:
    def __init__(self, familyName: str, fonts: list[TTFont]) -> None:

        self.__family_name: str = familyName
        self.__fonts: IntToObjDictionary[TTFont] = IntToObjDictionary()
        for font in fonts:
            # We allow for font duplication in the source collection.
            self.__fonts[int(font.style)] = font

    @property
    def count(self) -> int:
        return self.__fonts.count

    @property
    def family_name(self) -> str:
        return self.__family_name

    def get_font(self, style: FontStyle, isExactStyle: bool) -> TTFont:
        # Try an exact match first.
        font = self.__fonts[int(style)]
        if font is not None:
            return font

        if isExactStyle:
            return None

        # Try a non underline font
        try_style = style & (~FontStyle.Underline)
        font = self.__fonts[int(try_style)]
        if font is not None:
            return font

        # Try a non strikeout font
        try_style = style & (~FontStyle.Strikeout)
        font = self.__fonts[int(try_style)]
        if font is not None:
            return font

        # Try a non italic font.
        try_style = style & (~FontStyle.Italic)
        font = self.__fonts[int(try_style)]
        if font is not None:
            return font

        # Try a non bold font. Need to try this last - more precedence since it is more important
        # to get wide characters than to get italic characters. Italic is easier to simulate.
        try_style = style & (~FontStyle.Bold)
        font = self.__fonts[int(try_style)]
        if font is not None:
            return font

        # Now try the regular font.
        try_style = FontStyle.Regular
        font = self.__fonts[int(try_style)]
        if font is not None:
            return font

        # WORDSNET-24634 In case when regular style is not available MW seems to prefer Italic over Bold or BoldItalic.
        try_style = FontStyle.Italic
        font = self.__fonts[int(try_style)]
        if font is not None:
            return font

        # WORDSNET-25845 In this case there is only bold styles in family. We should use BoldItalic for Italic instead of Bold.
        try_style = style | FontStyle.Bold
        font = self.__fonts[int(try_style)]
        if font is not None:
            return font

        # Finally, return any font.
        for obj in self.__fonts.values:
            return obj

        return None