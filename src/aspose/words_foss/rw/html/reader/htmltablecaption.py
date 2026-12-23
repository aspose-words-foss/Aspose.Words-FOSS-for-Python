from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values import cssvalue
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
else:
    cssvalue = _lazy_import(globals(), 'cssvalue', 'aspose.words_foss.rw.html.css.rules.values', 'cssvalue')


class HtmlTableCaption:
    def __init__(self, node: HtmlElementNode, captionDeclarations: CssDeclarationCollection) -> None:
        self.__node: HtmlElementNode = node
        caption_side_declaration = captionDeclarations["caption-side"]
        self.__is_top_caption: bool = (caption_side_declaration is None) or (
            not caption_side_declaration.value.equals(cssvalue.CssValue.bottom())
        )

    @property
    def is_top_caption(self) -> bool:
        return self.__is_top_caption

    @property
    def node(self) -> HtmlElementNode:
        return self.__node