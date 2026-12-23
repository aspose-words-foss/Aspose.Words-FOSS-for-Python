from __future__ import annotations
from typing import cast

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.parser.csstokentype import CssTokenType
else:
    CssTokenType = _lazy_import(globals(), 'CssTokenType', 'aspose.words_foss.rw.html.css.parser.csstokentype', 'CssTokenType')


class CssToken:
    Eof: "CssToken"

    def __init__(self, tokenType: CssTokenType) -> None:
        self.__type = tokenType

    def is_delim(self, delimChar: str) -> bool:
        from aspose.words_foss.rw.html.css.parser.tokens.cssdelimtoken import CssDelimToken
        return self.type_ == CssTokenType.Delim and cast(CssDelimToken, self).value == delimChar

    def is_eof(self) -> bool:
        return self.type_ == CssTokenType.Eof

    def is_whitespace(self) -> bool:
        return self.type_ == CssTokenType.Whitespace

    @property
    def type_(self) -> CssTokenType:
        return self.__type

    @classmethod
    def _static_init(cls) -> None:
        cls.Eof = cls(CssTokenType.Eof)


CssToken._static_init()
