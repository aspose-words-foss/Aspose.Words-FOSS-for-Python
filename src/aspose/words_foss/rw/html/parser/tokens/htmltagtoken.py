from __future__ import annotations
from aspose.words_foss.rw.html.parser.htmltoken import HtmlToken
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.parser.htmlattributecollection import HtmlAttributeCollection
    from aspose.words_foss.rw.html.parser.htmltokentype import HtmlTokenType
else:
    HtmlTokenType = _lazy_import(globals(), 'HtmlTokenType', 'aspose.words_foss.rw.html.parser.htmltokentype', 'HtmlTokenType')


class HtmlTagToken(HtmlToken):
    def __init__(self, name: str, isStart: bool, isSelfClosing: bool, attributes: HtmlAttributeCollection) -> None:
        super().__init__(HtmlTokenType.Tag)

        self.name = name
        self.is_start = isStart
        self.is_self_closing = isSelfClosing
        self.attributes = attributes

    @property
    def attributes(self) -> HtmlAttributeCollection:
        return self.__attributes

    @attributes.setter
    def attributes(self, value: HtmlAttributeCollection) -> None:
        self.__attributes = value

    @property
    def is_self_closing(self) -> bool:
        return self.__is_self_closing

    @is_self_closing.setter
    def is_self_closing(self, value: bool) -> None:
        self.__is_self_closing = value

    @property
    def is_start(self) -> bool:
        return self.__is_start

    @is_start.setter
    def is_start(self, value: bool) -> None:
        self.__is_start = value

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value