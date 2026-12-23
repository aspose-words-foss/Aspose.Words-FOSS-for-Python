from __future__ import annotations
from aspose.words_foss.rw.markdown.listitemblock import ListItemBlock
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.rw.markdown.blockaction import BlockAction
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.markdownutil import to_list_marker
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    BlockAction = _lazy_import(globals(), 'BlockAction', 'aspose.words_foss.rw.markdown.blockaction', 'BlockAction')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    to_list_marker = _lazy_import(globals(), 'to_list_marker', 'aspose.words_foss.rw.markdown.markdownutil', 'to_list_marker')


class OrderedListItemBlock(ListItemBlock):

    def is_opening_char(self, c: str) -> bool:
        return stringutil.is_digit(ord(c)) or c == '.' or c == ')'

    @property
    def list_label_length(self) -> int:
        # The opening length is always greater or equal to 3 characters:
        # the first is label number, the second is a marker('.', ')') and the third one is space or tab.
        # Even if the list item is completely empty (i.e. has only digits and marker), the spec editor
        # at https://spec.commonmark.org/dingus/ parses it as three characters.
        length = self.opening_indentation_length + max(3, self.opening_length)

        # We need to consider also indentation of the first content block,
        # if it is not IndentedCode (see rule #2 of the spec).
        if not self.is_empty and self[0].type_ != BlockType.IndentedCode:
            length += self[0].indentation

        return length

    def try_parse(self, txtLine: str, start: int) -> bool:
        if not self.parse(txtLine, start):
            return False

        # There must be at least one digit and either '.' or ')'.
        if len(self.opening) < 2:
            return False

        if self.opening_indentation_length > self.MaxIndentationLength:
            return False

        # The opening sequence MUST start from a digit.
        if not stringutil.is_digit(ord(self.opening[0])):
            return False

        marker_delimiter_index = len(self.opening) - 1
        if self.opening[marker_delimiter_index].isspace():
            marker_delimiter_index -= 1

        # The number of digits must be less than 10.
        if marker_delimiter_index > 9:
            return False

        # The marker delimiter must be at the very end or just before ending whitespace.
        delimiter_index = next(
            (i for i, ch in enumerate(self.opening) if ch == '.' or ch == ')'),
            -1)
        if delimiter_index != marker_delimiter_index:
            return False

        # The opening sequence MUST be followed with at least one whitespace character,
        # or the block should be entirely empty.
        if (start + len(self.opening)) < len(txtLine):
            last_opening_char = self.opening[len(self.opening) - 1]
            if not last_opening_char.isspace():
                return False

        # Initially, list item block is awaiting another blocks to be parsed as its content.
        self.action = BlockAction.ReparseListItem
        self.set_marker(to_list_marker(self.opening[marker_delimiter_index]))
        self.set_start_at(formatterpal.parse_int(self.opening[0:marker_delimiter_index]))

        return True

    @property
    def type_(self) -> BlockType:
        return BlockType.OrderedListItem