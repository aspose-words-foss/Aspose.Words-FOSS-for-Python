from __future__ import annotations
from aspose.words_foss.rw.html.css.parser.tokens.csstexttoken import CssTextToken
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.parser.csstokentype import CssTokenType
else:
    CssTokenType = _lazy_import(globals(), 'CssTokenType', 'aspose.words_foss.rw.html.css.parser.csstokentype', 'CssTokenType')


class CssHashToken(CssTextToken):
    def __init__(self, text: str, isIdentifier: bool) -> None:
        super().__init__(CssTokenType.Hash, text)
        self.__is_identifier = isIdentifier

    @property
    def is_identifier(self) -> bool:
        return self.__is_identifier