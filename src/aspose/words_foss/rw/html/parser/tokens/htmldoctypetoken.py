from __future__ import annotations
from aspose.words_foss.rw.html.parser.htmltoken import HtmlToken
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.parser.htmltokentype import HtmlTokenType
else:
    HtmlTokenType = _lazy_import(globals(), 'HtmlTokenType', 'aspose.words_foss.rw.html.parser.htmltokentype', 'HtmlTokenType')


class HtmlDoctypeToken(HtmlToken):
    def __init__(self, name: str, publicId: str, systemId: str, forceQuirks: bool) -> None:
        super().__init__(HtmlTokenType.Doctype)
        self.__name: str = name
        self.__public_id: str = publicId
        self.__system_id: str = systemId
        self.__force_quirks: bool = forceQuirks

    @property
    def force_quirks(self) -> bool:
        return self.__force_quirks

    @property
    def name(self) -> str:
        return self.__name

    @property
    def public_id(self) -> str:
        return self.__public_id

    @property
    def system_id(self) -> str:
        return self.__system_id