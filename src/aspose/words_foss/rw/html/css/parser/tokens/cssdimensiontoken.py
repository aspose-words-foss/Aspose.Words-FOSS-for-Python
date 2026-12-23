from __future__ import annotations
from aspose.words_foss.rw.html.css.parser.tokens.cssnumbertoken import CssNumberToken
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.parser.csstokentype import CssTokenType
else:
    CssTokenType = _lazy_import(globals(), 'CssTokenType', 'aspose.words_foss.rw.html.css.parser.csstokentype', 'CssTokenType')


class CssDimensionToken(CssNumberToken):
    def __init__(self, value: float, unit: str, isInteger: bool, isSigned: bool) -> None:
        super().__init__(CssTokenType.Dimension, value, isInteger, isSigned)
        self.__unit = unit

    @property
    def unit(self) -> str:
        return self.__unit