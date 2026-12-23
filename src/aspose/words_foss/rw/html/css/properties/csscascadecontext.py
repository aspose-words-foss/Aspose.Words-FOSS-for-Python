from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection


class CssCascadeContext:
    def __init__(self, rootElementDeclarations: CssDeclarationCollection, parentElementDeclarations: CssDeclarationCollection, elementFontSize: float, isPseudoElement: bool) -> None:
        if rootElementDeclarations is not None:
            rootElementDeclarations.debug_check_all_computed()
        if parentElementDeclarations is not None:
            parentElementDeclarations.debug_check_all_computed()

        self.__root_element_declarations: CssDeclarationCollection = rootElementDeclarations
        self.__parent_element_declarations: CssDeclarationCollection = parentElementDeclarations
        self.__element_font_size: float = elementFontSize
        self.__is_pseudo_element: bool = isPseudoElement

    @property
    def element_font_size(self) -> float:
        return self.__element_font_size

    @property
    def is_pseudo_element(self) -> bool:
        return self.__is_pseudo_element

    @property
    def parent_element_declarations(self) -> CssDeclarationCollection:
        return self.__parent_element_declarations

    @property
    def root_element_declarations(self) -> CssDeclarationCollection:
        return self.__root_element_declarations