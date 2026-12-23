from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor


class TTGlyphColoredLayer:
    def __init__(self, glyphIndex: int, color: DrColor) -> None:
        self.__glyph_index = glyphIndex
        self.__color = color

    @property
    def color(self) -> DrColor:
        return self.__color

    @property
    def glyph_index(self) -> int:
        return self.__glyph_index