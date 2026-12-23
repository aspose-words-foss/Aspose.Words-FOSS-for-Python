from __future__ import annotations
from aspose.foundation.drawing.fonts.ttfontmetrics import TTFontMetrics
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.fonts.truetype.ttfont import TTFont


class TTFontVerticalMetrics(TTFontMetrics):
    def __init__(self, font: TTFont, sizePoints: float) -> None:
        super().__init__(font, sizePoints)

    def get_char_width_points(self, c: int, sizePoints: float) -> float:
        return self.get_raw_char_width_points(c, sizePoints)

    def get_raw_char_width_points(self, c: int, sizePoints: float) -> float:
        return self.font.design_units_to_points(
            self.font.get_char_advance_height_design_units(c), sizePoints
        )