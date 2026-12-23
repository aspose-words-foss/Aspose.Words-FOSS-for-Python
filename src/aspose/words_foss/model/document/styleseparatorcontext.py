from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.paragraph import Paragraph


class StyleSeparatorContext:
    def __init__(self) -> None:
        self.__style_separator_paragraph: Paragraph = None
        self.__line_break_paragraph: Paragraph = None
        self.__line_break_parent_node: CompositeNode = None
        self.__line_break_next_sibling: Node = None
        self.__line_break_prev_sibling: Node = None
        self.__is_repeated_insert_expected: bool = False

    @property
    def is_repeated_insert_expected(self) -> bool:
        return self.__is_repeated_insert_expected

    @is_repeated_insert_expected.setter
    def is_repeated_insert_expected(self, value: bool) -> None:
        self.__is_repeated_insert_expected = value

    @property
    def line_break_next_sibling(self) -> Node:
        return self.__line_break_next_sibling

    @line_break_next_sibling.setter
    def line_break_next_sibling(self, value: Node) -> None:
        self.__line_break_next_sibling = value

    @property
    def line_break_paragraph(self) -> Paragraph:
        return self.__line_break_paragraph

    @line_break_paragraph.setter
    def line_break_paragraph(self, value: Paragraph) -> None:
        self.__line_break_paragraph = value

    @property
    def line_break_parent_node(self) -> CompositeNode:
        return self.__line_break_parent_node

    @line_break_parent_node.setter
    def line_break_parent_node(self, value: CompositeNode) -> None:
        self.__line_break_parent_node = value

    @property
    def line_break_prev_sibling(self) -> Node:
        return self.__line_break_prev_sibling

    @line_break_prev_sibling.setter
    def line_break_prev_sibling(self, value: Node) -> None:
        self.__line_break_prev_sibling = value

    @property
    def style_separator_paragraph(self) -> Paragraph:
        return self.__style_separator_paragraph

    @style_separator_paragraph.setter
    def style_separator_paragraph(self, value: Paragraph) -> None:
        self.__style_separator_paragraph = value