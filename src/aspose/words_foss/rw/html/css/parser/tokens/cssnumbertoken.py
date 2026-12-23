from __future__ import annotations
from aspose.words_foss.rw.html.css.parser.csstoken import CssToken
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.parser.csstokentype import CssTokenType


class CssNumberToken(CssToken):
    def __init__(self, tokenType: CssTokenType, value: float, isInteger: bool, isSigned: bool) -> None:
        super().__init__(tokenType)
        self.__value = value
        self.__is_integer = isInteger
        self.__is_signed = isSigned

    @property
    def is_integer(self) -> bool:
        return self.__is_integer

    @property
    def is_signed(self) -> bool:
        return self.__is_signed

    @property
    def value(self) -> float:
        return self.__value