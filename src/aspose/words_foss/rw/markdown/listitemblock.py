from __future__ import annotations
import unicodedata
from abc import abstractmethod

from aspose.words_foss.rw.markdown.containerblock import ContainerBlock
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blockaction import BlockAction
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.listmarker import ListMarker
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
else:
    BlockAction = _lazy_import(globals(), 'BlockAction', 'aspose.words_foss.rw.markdown.blockaction', 'BlockAction')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    ListMarker = _lazy_import(globals(), 'ListMarker', 'aspose.words_foss.rw.markdown.listmarker', 'ListMarker')
    MarkdownBlockLevel = _lazy_import(globals(), 'MarkdownBlockLevel', 'aspose.words_foss.rw.markdown.markdownblocklevel', 'MarkdownBlockLevel')


class ListItemBlock(ContainerBlock):
    def __init__(self) -> None:
        super().__init__()
        self.__marker: ListMarker = ListMarker.None_
        self.__start_at: int = 0

    @property
    def block_level(self) -> MarkdownBlockLevel:
        return MarkdownBlockLevel.Block

    def get_closing(self, txtLine: str, start: int, end: int) -> str:
        return ""

    def get_content(self, txtLine: str, start: int, end: int) -> str:
        # ListItem does not have any own text as the content.
        # Instead, it contains other container blocks that constitute its content.
        return ""

    def get_level(self) -> int:
        level = 0
        parent_list_item = self.get_parent(BlockType.BulletListItem, BlockType.OrderedListItem)
        while parent_list_item is not None:
            level += 1
            parent_list_item = parent_list_item.get_parent(BlockType.BulletListItem, BlockType.OrderedListItem)

        return level

    def get_list_container(self) -> ContainerBlock:
        cur_list_item = self
        while True:
            first_block_of_list = cur_list_item

            # If a list item is a first child, then this list item starts a new list.
            if cur_list_item.is_first_child:
                break

            cur_list_item = cur_list_item.get_parent(BlockType.BulletListItem, BlockType.OrderedListItem)
            if cur_list_item is None:
                break

        return first_block_of_list.parent

    def get_opening(self, txtLine: str, start: int) -> str:
        opening = super().get_opening(txtLine, start)
        if len(opening) > 0:
            # There can be one whitespace character after main opening sequence.
            whitespace_idx = start + len(opening)
            if whitespace_idx < len(txtLine):
                if whitespace_idx < 0:
                    raise IndexError("Index was outside the bounds of the array.")
                c = txtLine[whitespace_idx]
                if unicodedata.category(c) in ("Zs", "Zl", "Zp") or c in "\t\n\x0b\x0c\r\x85":
                    opening = opening + c

        return opening

    def get_right_indentation(self, txtLine: str, start: int) -> str:
        return ""

    @property
    def is_level_start(self) -> bool:

        for block in self.parent:
            if block is self:
                break

            if block.type_ == BlockType.OrderedListItem or block.type_ == BlockType.BulletListItem:
                return False

        return True

    @property
    @abstractmethod
    def list_label_length(self) -> int:
        raise NotImplementedError

    @property
    def marker(self) -> ListMarker:
        return self.__marker

    def set_marker(self, marker: ListMarker) -> None:
        self.__marker = marker

    def set_start_at(self, startAt: int) -> None:
        self.__start_at = startAt

    @property
    def start_at(self) -> int:
        return self.__start_at

    def try_append(self, block: Block) -> bool:
        block_type = block.type_

        if block_type == BlockType.SetextHeading:
            # If SetextHeading has no any content, then we still can't say with certainty that this is
            # actually a heading. For example, it can be a HorizontalRule or just a regular Paragraph.
            if len(block.content_lines) > 0:
                self.add(block)

            return True

        if block_type == BlockType.BlankLine:
            # Blank line closes an empty list item.
            if self.is_empty or (self[0].type_ == BlockType.EndOfLine):
                return False

            # We don't want blank lines in our markdown tree, so just add an EOL.
            from aspose.words_foss.rw.markdown.endoflineblock import EndOfLineBlock
            self.add(EndOfLineBlock()).open_parents(BlockType.Quote)
            return True

        if block_type == BlockType.EndOfLine:
            # This is a special case: an empty bullet list cannot interrupt paragraph of the same level.
            # So this bullet list item should be converted to the paragraph continuation.
            if self.is_empty:
                from aspose.words_foss.rw.markdown.paragraphblock import ParagraphBlock
                prev_paragraph_block = self.previous_sibling
                if isinstance(prev_paragraph_block, ParagraphBlock):
                    prev_paragraph_block.open()
                    prev_paragraph_block.content_lines.append(self.opening)

                    self.action = BlockAction.Remove
                    return True

            self.add(block)
            return True

        if block_type == BlockType.Table:
            return False

        # Everything can be added to the list item when it is in an appropriate state.
        if self.action == BlockAction.ReparseListItem:
            # This list item can be inside a Quote, so it might be closed
            # to account its nesting level and we should open it now.
            self.open_parents(BlockType.Quote)

            self.add(block)
            return True

        return False