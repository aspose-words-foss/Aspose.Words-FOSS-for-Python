from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.fonts.truetype.ttglyphcoloredinfo import TTGlyphColoredInfo


class TTGlyph:
    def __init__(self, glyphIndex: int, advanceWidth: int, leftSideBearing: int, advanceHeight: int, topSideBearing: int) -> None:
        self.__char_code: int = 0
        self.__glyph_index: int = glyphIndex
        self.__advance_width: int = advanceWidth
        self.__left_side_bearing: int = leftSideBearing
        self.__advance_height: int = advanceHeight
        self.__top_side_bearing: int = topSideBearing
        self.__colored_info = None

    @property
    def advance_height(self) -> int:
        return self.__advance_height

    @property
    def advance_width(self) -> int:
        return self.__advance_width

    @property
    def char_code(self) -> int:
        return self.__char_code

    @char_code.setter
    def char_code(self, value: int) -> None:
        self.__char_code = value

    @property
    def colored_info(self) -> TTGlyphColoredInfo:
        return self.__colored_info

    @colored_info.setter
    def colored_info(self, value: TTGlyphColoredInfo) -> None:
        self.__colored_info = value

    @property
    def glyph_index(self) -> int:
        return self.__glyph_index

    @property
    def is_colored(self) -> bool:
        return self.colored_info is not None

    @property
    def left_side_bearing(self) -> int:
        return self.__left_side_bearing

    def to_string(self) -> str:
        return "'{0}' \\{0}\t{1}".format(self.char_code, self.glyph_index)

    def __str__(self) -> str:
        return self.to_string()

    @property
    def top_side_bearing(self) -> int:
        return self.__top_side_bearing