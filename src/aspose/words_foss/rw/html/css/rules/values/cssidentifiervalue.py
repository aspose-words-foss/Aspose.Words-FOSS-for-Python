from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import cssescape
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.rw.html.css.parser import csscolorparser
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
else:
    cssescape = _lazy_import(globals(), 'cssescape', 'aspose.foundation.common', 'cssescape')
    csscolorparser = _lazy_import(globals(), 'csscolorparser', 'aspose.words_foss.rw.html.css.parser', 'csscolorparser')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')


class CssIdentifierValue(CssValue):
    def __init__(self, identifier: str) -> None:
        super().__init__(CssValueType.Identifier, identifier)
        self.__identifier: str = identifier
        self.__lower_case_identifier: str = identifier.lower()

    def do_equals(self, other: CssValue) -> bool:
        # This behaviour increases performance by ~2%.
        return self.__lower_case_identifier == other.__lower_case_identifier

    def get_hash_code(self) -> int:
        result = hash(self.__lower_case_identifier)
        # Java-changed: casting enum to int is analog of GetHashCode().
        result = (result * 397) ^ int(self.value_type)
        return ((result + 0x80000000) & 0xFFFFFFFF) - 0x80000000

    def __hash__(self) -> int:
        return self.get_hash_code()

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def parse_as_color(self) -> DrColor:
        return csscolorparser.parse_color_name(self.__identifier)

    @overload
    def to_css(self, sb: StringBuilder, /) -> None: ...
    @overload
    def to_css(self) -> str: ...
    def to_css(self, sb: StringBuilder = ..., /) -> None | str:
        if sb is ...:
            return CssValue.to_css(self)
        sb.append(cssescape.escape_identifier(self.__identifier))

    @property
    def value(self) -> str:
        return self.__identifier