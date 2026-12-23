from __future__ import annotations
from aspose.words_foss.rw.html.css.parser.csstoken import CssToken
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.parser.csstokentype import CssTokenType


class CssTextToken(CssToken):
    def __init__(self, tokenType: CssTokenType, text: str) -> None:
        super().__init__(tokenType)
        self.__text = text

    @property
    def text(self) -> str:
        return self.__text