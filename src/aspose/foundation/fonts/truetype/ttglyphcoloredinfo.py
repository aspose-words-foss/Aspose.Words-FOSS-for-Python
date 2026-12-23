from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.fonts.truetype.ttglyphcoloredlayer import TTGlyphColoredLayer


class TTGlyphColoredInfo:
    def __init__(self, layers: list[TTGlyphColoredLayer]) -> None:
        self.__layers = layers

    @property
    def layers(self) -> list[TTGlyphColoredLayer]:
        return self.__layers