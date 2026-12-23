from __future__ import annotations

from typing import overload

from aspose.words_foss.model.styles.styletype import StyleType
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.selectors.cssselector import CssSelector


class HtmlSelectorStyleCacheKey:
    def __init__(self, selector: CssSelector, styleType: StyleType) -> None:
        self.__selector: CssSelector = selector
        self.__style_type: StyleType = styleType

    @overload
    def equals(self, obj: object, /) -> bool: ...
    @overload
    def equals(self, other: HtmlSelectorStyleCacheKey, /) -> bool: ...
    def equals(self, obj: object | HtmlSelectorStyleCacheKey, /) -> bool:
        if obj is None:
            return False
        if obj is self:
            return True
        if type(obj) is not type(self):
            return False
        other = obj
        return self.__selector == other.__selector and self.__style_type == other.__style_type

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    def get_hash_code(self) -> int:
        h = ((hash(self.__selector) + 2**31) & 0xFFFFFFFF) - 2**31
        h = ((h * 397 + 2**31) & 0xFFFFFFFF) - 2**31
        return h ^ int(self.__style_type)

    @property
    def selector(self) -> CssSelector:
        return self.__selector

    @property
    def style_type(self) -> StyleType:
        return self.__style_type