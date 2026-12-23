from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.csscomputeddeclaration import CssComputedDeclaration
    from aspose.words_foss.rw.html.css.cssdisplaytype import CssDisplayType
    from aspose.words_foss.rw.html.css.documentstyleresolver.backgroundresolver.elementbackgroundinfo import ElementBackgroundInfo
    from aspose.words_foss.rw.html.css.documentstyleresolver.htmlelementinfo import HtmlElementInfo
else:
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssComputedDeclaration = _lazy_import(globals(), 'CssComputedDeclaration', 'aspose.words_foss.rw.html.css.rules.csscomputeddeclaration', 'CssComputedDeclaration')
    CssDisplayType = _lazy_import(globals(), 'CssDisplayType', 'aspose.words_foss.rw.html.css.cssdisplaytype', 'CssDisplayType')
    ElementBackgroundInfo = _lazy_import(globals(), 'ElementBackgroundInfo', 'aspose.words_foss.rw.html.css.documentstyleresolver.backgroundresolver.elementbackgroundinfo', 'ElementBackgroundInfo')


class BackgroundResolver:
    def __init__(self) -> None:
        self.__background_stack: list[ElementBackgroundInfo] = []

    @property
    def current_element_background(self) -> ElementBackgroundInfo:
        if len(self.__background_stack) == 0 or self.__background_stack[-1].is_top_level_container:
            return ElementBackgroundInfo.empty_top_level_container()
        return self.__background_stack[-1]

    @staticmethod
    def is_container(elementInfo: HtmlElementInfo) -> bool:
        return (
            elementInfo.Element.element_name == "body"
            or elementInfo.DisplayType == CssDisplayType.Table
            or elementInfo.DisplayType == CssDisplayType.TableCell
        )

    def pop_background(self) -> None:
        if len(self.__background_stack) == 0:
            return

        self.__background_stack.pop()

    def push_background(self, elementInfo: HtmlElementInfo) -> None:

        if elementInfo is None:
            return

        background_declaration = elementInfo.declarations["background-color"]
        if not isinstance(background_declaration, CssComputedDeclaration):
            background_declaration = None
        if background_declaration is not None and background_declaration.value.equals(CssValue.transparent()):
            # Ignore transparent backgrounds so lower-level backgrounds will be visible through them.
            background_declaration = None

        # Background color already processed for these elements.
        is_top_level_container = (elementInfo.Element.element_name == "html") or (
            elementInfo.Element.element_name == "body"
        )

        current = self.current_element_background
        block_background_color = current.block_background_declaration
        inline_background_color = current.inline_background_declaration

        # Defines current background colors for block or inline elements.
        if not is_top_level_container and background_declaration is not None:
            if elementInfo.IsBlockLevelElement:
                # Addition background for block elements resets background for inline elements.
                block_background_color = background_declaration
                inline_background_color = None
            else:
                inline_background_color = background_declaration

        item = ElementBackgroundInfo(
            block_background_color,
            inline_background_color,
            is_top_level_container,
            current,
            self.is_container(elementInfo),
        )

        self.__background_stack.append(item)