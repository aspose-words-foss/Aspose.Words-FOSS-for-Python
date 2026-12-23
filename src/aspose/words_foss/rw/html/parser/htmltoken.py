from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.parser.htmltokentype import HtmlTokenType


class HtmlToken:
    def __init__(self, type: HtmlTokenType) -> None:
        self.__type: HtmlTokenType = type

    @property
    def type_(self) -> HtmlTokenType:
        return self.__type