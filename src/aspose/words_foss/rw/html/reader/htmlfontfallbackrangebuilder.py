from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.rw.html.reader.htmlfontfallbackrange import HtmlFontFallbackRange
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    HtmlFontFallbackRange = _lazy_import(globals(), 'HtmlFontFallbackRange', 'aspose.words_foss.rw.html.reader.htmlfontfallbackrange', 'HtmlFontFallbackRange')


class HtmlFontFallbackRangeBuilder:
    def __init__(self) -> None:
        self.__ranges: list[HtmlFontFallbackRange] = []
        self.__current_range_text: StringBuilder = StringBuilder()
        self.__current_range_fallback_font_name: str = None

    def append(self, text: str, fallbackFontName: str) -> None:
        if self.__current_range_fallback_font_name != fallbackFontName:
            self.close_current_range()
        self.__current_range_text.append(text)
        self.__current_range_fallback_font_name = fallbackFontName

    def close_current_range(self) -> None:
        if self.__current_range_text.length > 0:
            self.__ranges.append(
                HtmlFontFallbackRange(
                    self.__current_range_text.to_string(),
                    self.__current_range_fallback_font_name,
                )
            )
            self.__current_range_text.length = 0

    def get_ranges(self) -> list[HtmlFontFallbackRange]:
        self.close_current_range()
        return list(self.__ranges)