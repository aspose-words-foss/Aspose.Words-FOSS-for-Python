from __future__ import annotations
from aspose.foundation.drawing.fonts.idrfontmetrics import IDrFontMetrics
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.bidi.stringutf32enumerator import StringUtf32Enumerator
    from aspose.foundation.fonts.truetype.ttfont import TTFont
else:
    StringUtf32Enumerator = _lazy_import(globals(), 'StringUtf32Enumerator', 'aspose.foundation.bidi.stringutf32enumerator', 'StringUtf32Enumerator')


class TTFontMetrics(IDrFontMetrics):
    def __init__(self, font: TTFont, sizePoints: float) -> None:
        self.__string_enumerator: StringUtf32Enumerator = StringUtf32Enumerator("")
        self.__font = font

        ascent = float(font.ascent)
        descent = float(font.descent)
        line_spacing = float(font.line_spacing)

        self.ascent_raw_points = self.font.design_units_to_points(ascent, sizePoints)
        self.descent_raw_points = self.font.design_units_to_points(descent, sizePoints)

        self.ascent_points = self.font.design_units_to_points(ascent, sizePoints)
        self.descent_points = self.font.design_units_to_points(descent, sizePoints)
        self.line_spacing_points = self.font.design_units_to_points(line_spacing, sizePoints)

    @property
    def ascent_points(self) -> float:
        return self.__ascent_points

    @ascent_points.setter
    def ascent_points(self, value: float) -> None:
        self.__ascent_points = value

    @property
    def ascent_raw_points(self) -> float:
        return self.__ascent_raw_points

    @ascent_raw_points.setter
    def ascent_raw_points(self, value: float) -> None:
        self.__ascent_raw_points = value

    @property
    def descent_points(self) -> float:
        return self.__descent_points

    @descent_points.setter
    def descent_points(self, value: float) -> None:
        self.__descent_points = value

    @property
    def descent_raw_points(self) -> float:
        return self.__descent_raw_points

    @descent_raw_points.setter
    def descent_raw_points(self, value: float) -> None:
        self.__descent_raw_points = value

    @property
    def font(self) -> TTFont:
        return self.__font

    def get_char_width_points(self, c: int, sizePoints: float) -> float:
        raise NotImplementedError

    def get_raw_char_width_points(self, c: int, sizePoints: float) -> float:
        raise NotImplementedError

    def get_text_width_points(self, text: str, sizePoints: float) -> float:
        result = 0.0
        # Performance optimization. Use the field instead of creating a new
        # StringUtf32Enumerator object to reduce memory allocations and fragmentation.
        self.__string_enumerator.set_text(text)
        for c in self.__string_enumerator:
            result += self.get_char_width_points(c, sizePoints)

        return result

    @property
    def line_spacing_points(self) -> float:
        return self.__line_spacing_points

    @line_spacing_points.setter
    def line_spacing_points(self, value: float) -> None:
        self.__line_spacing_points = value