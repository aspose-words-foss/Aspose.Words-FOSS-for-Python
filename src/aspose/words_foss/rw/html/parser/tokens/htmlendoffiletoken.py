from __future__ import annotations
from aspose.words_foss.rw.html.parser.htmltoken import HtmlToken
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.parser.htmltokentype import HtmlTokenType
else:
    HtmlTokenType = _lazy_import(globals(), 'HtmlTokenType', 'aspose.words_foss.rw.html.parser.htmltokentype', 'HtmlTokenType')


class HtmlEndOfFileToken(HtmlToken):
    def __init__(self) -> None:
        super().__init__(HtmlTokenType.EndOfFile)