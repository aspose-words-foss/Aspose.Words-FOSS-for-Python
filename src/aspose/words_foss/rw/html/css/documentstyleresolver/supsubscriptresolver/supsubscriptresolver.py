from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.csscomputeddeclaration import CssComputedDeclaration
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssverticalalign import CssVerticalAlign
    from aspose.words_foss.rw.html.css.documentstyleresolver.htmlelementinfo import HtmlElementInfo
else:
    CssComputedDeclaration = _lazy_import(globals(), 'CssComputedDeclaration', 'aspose.words_foss.rw.html.css.rules.csscomputeddeclaration', 'CssComputedDeclaration')
    CssVerticalAlign = _lazy_import(globals(), 'CssVerticalAlign', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssverticalalign', 'CssVerticalAlign')


class SupSubScriptResolver:
    def __init__(self) -> None:
        self.__info_stack: list[CssVerticalAlign] = []

    @property
    def current_element_info(self) -> CssVerticalAlign:
        if not self.__info_stack:
            raise RuntimeError("Stack empty.")
        return self.__info_stack[-1]

    def pop(self) -> None:
        if not self.__info_stack:
            raise RuntimeError("Stack empty.")
        self.__info_stack.pop()

    def push(self, elementInfo: HtmlElementInfo) -> None:
        vertical_align_value = None

        # The style propagation to the nested element is allowed if element is not located in block-level element.
        if not elementInfo.IsBlockLevelElement:
            declaration = elementInfo.declarations["vertical-align"]
            vertical_align_declaration = declaration if isinstance(declaration, CssComputedDeclaration) else None
            if vertical_align_declaration is not None:
                vertical_align_value = vertical_align_declaration.value

            if vertical_align_value is None and len(self.__info_stack) > 0:
                prev_info = self.__info_stack[-1]
                vertical_align_value = prev_info.vertical_align_value

        self.__info_stack.append(CssVerticalAlign(vertical_align_value))