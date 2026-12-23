from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import w3cnamespaces
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
else:
    w3cnamespaces = _lazy_import(globals(), 'w3cnamespaces', 'aspose.foundation.common', 'w3cnamespaces')


class HtmlFixedPageDetector:
    def __init__(self) -> None:
        self.__is_fixed_page_html: bool = False

    @property
    def is_fixed_page_html(self) -> bool:
        return self.__is_fixed_page_html

    @is_fixed_page_html.setter
    def is_fixed_page_html(self, value: bool) -> None:
        self.__is_fixed_page_html = value

    def process_html_element_node(self, name: str, ns: str, declarations: CssDeclarationCollection) -> None:
        # If we're already sure that the document is fixed-page HTML, we skip all futher steps.
        if self.is_fixed_page_html:
            return

        # Skip SVG.
        if ns == w3cnamespaces.Svg:
            return

        # Skip all insignificant elements.
        if name not in ("div", "span", "input", "select"):
            return

        # Each significant element in a fixed-page document must be absolutely positioned.
        if declarations.contains_identifier("position", "absolute"):
            if (declarations["top"] is not None or
                    declarations["right"] is not None or
                    declarations["bottom"] is not None or
                    declarations["left"] is not None):
                self.is_fixed_page_html = True