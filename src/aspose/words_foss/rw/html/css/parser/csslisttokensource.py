from __future__ import annotations
from aspose.words_foss.rw.html.css.parser.csstokensource import CssTokenSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.parser.csstoken import CssToken
else:
    CssToken = _lazy_import(globals(), 'CssToken', 'aspose.words_foss.rw.html.css.parser.csstoken', 'CssToken')


class CssListTokenSource(CssTokenSource):
    def __init__(self, tokens: list[CssToken]) -> None:
        self.__tokens: list[CssToken] = tokens
        self.__position: int = -1

    def consume(self) -> CssToken:
        if self.__position < len(self.__tokens):
            self.__position += 1
        if 0 <= self.__position < len(self.__tokens):
            result = self.__tokens[self.__position]
        else:
            result = CssToken.Eof
        return result

    def reconsume(self) -> None:
        if self.__position >= 0:
            self.__position -= 1