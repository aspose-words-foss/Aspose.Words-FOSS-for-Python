from __future__ import annotations
from aspose.words_foss.rw.html.css.parser.csstoken import CssToken
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.parser.csstokentype import CssTokenType
else:
    CssTokenType = _lazy_import(globals(), 'CssTokenType', 'aspose.words_foss.rw.html.css.parser.csstokentype', 'CssTokenType')


class CssDelimToken(CssToken):
    def __init__(self, value: str) -> None:
        super().__init__(CssTokenType.Delim)
        self.__value = value

    @property
    def value(self) -> str:
        return self.__value
