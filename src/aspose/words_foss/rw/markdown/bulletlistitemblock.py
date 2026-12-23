from __future__ import annotations
from aspose.words_foss.rw.markdown.listitemblock import ListItemBlock
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.blockaction import BlockAction
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.markdownutil import to_list_marker
else:
    BlockAction = _lazy_import(globals(), 'BlockAction', 'aspose.words_foss.rw.markdown.blockaction', 'BlockAction')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    to_list_marker = _lazy_import(globals(), 'to_list_marker', 'aspose.words_foss.rw.markdown.markdownutil', 'to_list_marker')


class BulletListItemBlock(ListItemBlock):
    def is_opening_char(self, c: str) -> bool:
        return c == '-' or c == '+' or c == '*'

    @property
    def list_label_length(self) -> int:
        # The opening length is always greater or equal to 2 characters:
        # the first one is a bullet marker('-', '+', '*') and the second one is space or tab.
        # Even if the list item is completely empty (i.e. has only bullet marker), the spec editor
        # at https://spec.commonmark.org/dingus/ parses it as two characters.
        length = self.opening_indentation_length + max(2, self.opening_length)

        # We need to consider also indentation of the first content block,
        # if it is not IndentedCode (see rule #2 of the spec).
        if not self.is_empty and self[0].type_ != BlockType.IndentedCode:
            length += self[0].indentation

        return length

    @property
    def opening_search_limit(self) -> int:
        return 1

    def try_parse(self, txtLine: str, start: int) -> bool:
        if not self.parse(txtLine, start):
            return False

        if len(self.opening) == 0:
            return False

        if self.opening_indentation_length > self.MaxIndentationLength:
            return False

        # The opening sequence MUST be followed with at least one whitespace character,
        # or the block should be entirely empty.
        if (start + len(self.opening)) < len(txtLine):
            last_opening_char = self.opening[len(self.opening) - 1]
            if not last_opening_char.isspace():
                return False

        # Initially, list item block is awaiting another blocks to be parsed as its content.
        self.action = BlockAction.ReparseListItem
        self.set_marker(to_list_marker(self.opening[0]))

        return True

    @property
    def type_(self) -> BlockType:
        return BlockType.BulletListItem