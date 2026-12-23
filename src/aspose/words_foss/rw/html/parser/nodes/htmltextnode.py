from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.parser.htmlnode import HtmlNode
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.rw.html import htmlconstants
    from aspose.words_foss.rw.htmlcommon import htmlutil
    from aspose.words_foss.rw.html.parser.xmlserializationcontext import XmlSerializationContext
else:
    htmlconstants = _lazy_import(globals(), 'htmlconstants', 'aspose.words_foss.rw.html', 'htmlconstants')
    htmlutil = _lazy_import(globals(), 'htmlutil', 'aspose.words_foss.rw.htmlcommon', 'htmlutil')


class HtmlTextNode(HtmlNode):
    def __init__(self, text: str) -> None:
        super().__init__()
        self.__text: str = text
        self.__text_has_non_ignored_characters: bool = False

    def build_node_box_layout(self, isStart: bool, preformattedWhitespace: bool) -> bool:
        if not isStart:
            # This should never happen since text nodes cannot have children.
            return True

        # Text nodes cannot be empty; they always contain some characters (whitespace or usual).
        # If whitespace is meaningful (preformatted), any text will be meaningful.
        # If whitespace is ignored, only text that contains characters other than whitespace will be meaningful.
        if preformattedWhitespace:
            self.__text_has_non_ignored_characters = True
        else:
            self.__text_has_non_ignored_characters = htmlutil.contains_anything_but_whitespaces(self.__text, True)

        # The return value doesn't really matter here because text nodes cannot have children and therefore cannot be
        # "subtree roots". Let's return "true" to indicate that no special processing is needed.
        return True

    def contains_text(self) -> bool:
        return self.__text_has_non_ignored_characters

    def is_box_or_contains_boxes(self) -> bool:
        # Text nodes are not boxes and cannot contain other boxes.
        return False

    @overload
    def serialize_to_xml(self, result: StringBuilder, serializationContext: XmlSerializationContext, /) -> None: ...
    @overload
    def serialize_to_xml(self) -> str: ...
    def serialize_to_xml(self, result: StringBuilder = ..., serializationContext: XmlSerializationContext = ..., /) -> None | str:
        if result is ...:
            return HtmlNode.serialize_to_xml(self)
        for c in self.__text:
            if c == '&':
                result.append("&amp;")
            elif c == '\u00a0':
                # The "&nbsp;" entity is not defined in XML, so a numeric character reference is used instead.
                result.append(htmlconstants.NoBreakSpaceHtmlNumericRef)
            elif c == '<':
                result.append("&lt;")
            elif c == '>':
                result.append("&gt;")
            else:
                result.append(c)
        return None

    @property
    def text(self) -> str:
        return self.__text