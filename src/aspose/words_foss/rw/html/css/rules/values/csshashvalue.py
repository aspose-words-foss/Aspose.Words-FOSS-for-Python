from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from aspose.foundation.common import formatterpal
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.rw.html.css.parser.csscolorparser import parse_hex_color
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    parse_hex_color = _lazy_import(globals(), 'parse_hex_color', 'aspose.words_foss.rw.html.css.parser.csscolorparser', 'parse_hex_color')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')


class CssHashValue(CssValue):
    def __init__(self, text: str) -> None:
        super().__init__(CssValueType.Hash, text)
        self.__text = text

    def do_equals(self, other: CssValue) -> bool:
        return self.__text == other.text

    @overload
    @staticmethod
    def from_color(color: DrColor, /) -> CssHashValue: ...
    @overload
    @staticmethod
    def from_color(argb: int, /) -> CssHashValue: ...
    @overload
    @staticmethod
    def from_color(r: int, g: int, b: int, /) -> CssHashValue: ...
    @staticmethod
    def from_color(color: DrColor | int, g: int = ..., b: int = ..., /) -> CssHashValue:
        if isinstance(color, DrColor):
            return CssHashValue.from_color(color.to_argb())
        if g is ... and b is ...:
            argb = color
            blue = argb & 0xFF
            argb >>= 8
            green = argb & 0xFF
            argb >>= 8
            red = argb & 0xFF
            return CssHashValue.from_color(red, green, blue)
        r = color
        return CssHashValue(
            formatterpal.int_to_str_x_2_lower(r & 0xFF)
            + formatterpal.int_to_str_x_2_lower(g & 0xFF)
            + formatterpal.int_to_str_x_2_lower(b & 0xFF)
        )

    def parse_as_color(self) -> DrColor:
        return parse_hex_color(self.__text)

    @property
    def text(self) -> str:
        return self.__text

    @overload
    def to_css(self, sb: StringBuilder, /) -> None: ...
    @overload
    def to_css(self) -> str: ...
    def to_css(self, sb: StringBuilder = ..., /) -> None | str:
        if sb is ...:
            return CssValue.to_css(self)
        sb.append('#')
        sb.append(self.__text)
        return None