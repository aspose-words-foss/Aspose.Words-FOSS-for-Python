from __future__ import annotations

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.csscomputeddeclaration import CssComputedDeclaration
    from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration


class ElementBackgroundInfo:
    __empty_top_level_container: ElementBackgroundInfo

    def __init__(self, blockBackgroundDeclaration: CssComputedDeclaration, inlineBackgroundDeclaration: CssComputedDeclaration, isTopLevelContainer: bool, parent: ElementBackgroundInfo, isContainer: bool) -> None:
        self.__block_background_declaration: CssComputedDeclaration = blockBackgroundDeclaration
        self.__inline_background_declaration: CssComputedDeclaration = inlineBackgroundDeclaration
        self.__is_top_level_container: bool = isTopLevelContainer
        self.__parent: ElementBackgroundInfo = parent
        self.__is_container: bool = isContainer

    @classmethod
    def _static_init(cls) -> None:
        cls.__empty_top_level_container = cls(None, None, True, None, True)

    @property
    def block_background_declaration(self) -> CssComputedDeclaration:
        return self.__block_background_declaration

    @staticmethod
    def empty_top_level_container() -> ElementBackgroundInfo:
        return ElementBackgroundInfo.__empty_top_level_container

    def get_container_background_color(self) -> CssComputedDeclaration:
        item = self.__parent
        while item is not None:
            if item.__is_container:
                return item.block_background_declaration
            item = item.__parent
        return None

    def get_font_background_color(self) -> CssDeclaration:
        if (not self.is_inline_background_empty) and (not self.is_block_background_same_as_inline_background):
            return self.inline_background_declaration
        return None

    def get_paragraph_background_color(self) -> CssDeclaration:
        if (not self.is_block_background_empty) and (not self.is_block_background_same_as_container):
            return self.block_background_declaration
        return None

    def get_table_background_color(self) -> CssDeclaration:
        if (not self.is_block_background_empty) and (not self.is_block_background_same_as_container):
            return self.block_background_declaration
        return None

    @property
    def inline_background_declaration(self) -> CssComputedDeclaration:
        return self.__inline_background_declaration

    @property
    def is_block_background_empty(self) -> bool:
        return self.block_background_declaration is None

    @property
    def is_block_background_same_as_container(self) -> bool:
        block = self.block_background_declaration
        container_color = self.get_container_background_color()
        return (block is None and container_color is None) or (
            block is not None
            and container_color is not None
            and block.value.equals(container_color.value)
        )

    @property
    def is_block_background_same_as_inline_background(self) -> bool:
        return (
            (not self.is_inline_background_empty)
            and (not self.is_block_background_empty)
            and self.block_background_declaration.value.equals(self.inline_background_declaration.value)
        )

    @property
    def is_inline_background_empty(self) -> bool:
        return self.inline_background_declaration is None

    @property
    def is_top_level_container(self) -> bool:
        return self.__is_top_level_container


ElementBackgroundInfo._static_init()