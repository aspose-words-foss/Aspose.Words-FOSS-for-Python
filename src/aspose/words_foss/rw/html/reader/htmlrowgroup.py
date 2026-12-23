from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssboxborders import CssBoxBorders
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
else:
    CssBoxBorders = _lazy_import(globals(), 'CssBoxBorders', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssboxborders', 'CssBoxBorders')


class HtmlRowGroup:
    def __init__(self, node: HtmlElementNode, declarations: CssDeclarationCollection) -> None:
        self.__node: HtmlElementNode = node
        self.__css_borders: CssBoxBorders = CssBoxBorders.create_borders(declarations, False)
        self.__declarations: CssDeclarationCollection = declarations

    @property
    def css_borders(self) -> CssBoxBorders:
        return self.__css_borders

    @property
    def declarations(self) -> CssDeclarationCollection:
        return self.__declarations

    @property
    def is_thead(self) -> bool:
        return self.__node.name == "thead"

    @property
    def node(self) -> HtmlElementNode:
        return self.__node