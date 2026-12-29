from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, overload

from aspose.words_foss import _fast_blocks
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.markdown.blockaction import BlockAction
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
    from aspose.words_foss.model.loading.markdownloadoptions import MarkdownLoadOptions
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    BlockAction = _lazy_import(globals(), 'BlockAction', 'aspose.words_foss.rw.markdown.blockaction', 'BlockAction')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    MarkdownLoadOptions = _lazy_import(globals(), 'MarkdownLoadOptions', 'aspose.words_foss.model.loading.markdownloadoptions', 'MarkdownLoadOptions')

if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.containerblock import ContainerBlock
    from aspose.words_foss.rw.markdown.markdowndocument import MarkdownDocument
    from aspose.words_foss.rw.markdown.reader.markdownreadercontext import MarkdownReaderContext


class Block(ABC):
    MaxIndentationLength: int = 3

    def __init__(self) -> None:
        self.__action: BlockAction = BlockAction(0)
        self.__parent: "ContainerBlock" = None
        self.__document: "MarkdownDocument" = None
        self.__is_opened: bool = True
        self.__opening_indentation: str = ""
        self.__opening: str = ""
        self.__content_line: str = ""
        self.__closing: str = ""
        self.__closing_indentation: str = ""
        self._place = 0
        self._open_children = ()

    @property
    def action(self) -> BlockAction:
        return self.__action

    @action.setter
    def action(self, value: BlockAction) -> None:
        self.__action = value

    @property
    def allow_closing_without_opening(self) -> bool:
        return False

    @property
    @abstractmethod
    def block_level(self) -> MarkdownBlockLevel:
        raise NotImplementedError

    def close(self) -> None:
        if self.__is_opened:
            self.__is_opened = False
            if self.__parent is not None and not self._open_children:
                _fast_blocks.closed(self)

    def close_parents(self, type: BlockType) -> None:
        cur_parent = self.__parent
        while cur_parent is not None and cur_parent.type_ == type:
            cur_parent.close()
            cur_parent = cur_parent.parent

    @property
    def closing(self) -> str:
        return self.__closing

    @property
    def content_line(self) -> str:
        return self.__content_line

    @property
    def content_line_indentation_length(self) -> int:
        from aspose.words_foss.rw.markdown import markdownutil

        non_whitespace_index = stringutil.index_of_non_whitespace(self.__content_line)
        if non_whitespace_index == -1:
            return len(self.__content_line)

        return markdownutil.get_length(self.__content_line[0:non_whitespace_index])

    @property
    def document(self) -> "MarkdownDocument":
        if self.__document is None:
            self.__document = self.get_parent(BlockType.Document)

        return self.__document

    def get_closing(self, txtLine: str, start: int, end: int) -> str:

        cur_position = end

        # It is assumed that a closing sequence of characters is the same as an opening one.
        while cur_position >= start and self.is_opening_char(txtLine[cur_position]):
            cur_position -= 1

        # There MUST be a whitespace before a closing sequence of characters.
        # Otherwise, we cannot distinguish it from a content tail.
        if cur_position < 0 or not stringutil.is_white_space(ord(txtLine[cur_position])):
            return ""

        length = end - cur_position
        return txtLine[cur_position + 1:cur_position + 1 + length] if length > 0 else ""

    def get_content(self, txtLine: str, start: int, end: int) -> str:
        length = end - start + 1
        return txtLine[start:start + length] if length > 0 else ""

    def get_left_indentation(self, txtLine: str, start: int) -> str:

        cur_position = start
        while cur_position < len(txtLine) and self.is_indentation_char(txtLine[cur_position]):
            cur_position += 1

        length = cur_position - start
        return txtLine[start:start + length] if length > 0 else ""

    def get_opening(self, txtLine: str, start: int) -> str:
        from aspose.words_foss.rw.markdown import markdownutil


        cur_position = start
        length = 0
        while cur_position < len(txtLine) and self.is_opening_char(txtLine[cur_position]):
            length += markdownutil.get_length(txtLine[cur_position])
            cur_position += 1

            if length == self.opening_search_limit:
                break

        return txtLine[start:cur_position] if length > 0 else ""

    @overload
    def get_parent(self, type: BlockType, /) -> "ContainerBlock": ...
    @overload
    def get_parent(self, type: BlockType, isOpened: bool, /) -> "ContainerBlock": ...
    @overload
    def get_parent(self, *types: BlockType) -> "ContainerBlock": ...
    def get_parent(self, *types: BlockType | bool) -> "ContainerBlock":
        if len(types) == 1 and isinstance(types[0], BlockType):
            cur_parent = self.__parent
            while cur_parent is not None:
                if cur_parent.type_ == types[0]:
                    return cur_parent
                cur_parent = cur_parent.parent
            return None

        if len(types) == 2 and isinstance(types[0], BlockType) and isinstance(types[1], bool):
            cur_parent = self.__parent
            while cur_parent is not None:
                if cur_parent.type_ == types[0] and cur_parent.is_opened == types[1]:
                    return cur_parent
                cur_parent = cur_parent.parent
            return None

        cur_parent = self.__parent
        while cur_parent is not None:
            if cur_parent.has_type(*types):
                return cur_parent
            cur_parent = cur_parent.parent
        return None

    def get_previous_deep_traversed(self, isOpened: bool, *types: BlockType) -> "Block":
        if not isOpened:
            return self._previous_deep_traversed_port(isOpened, *types)
        parent = self.__parent
        place = self.index
        while parent is not None:
            for block in reversed(parent._open_children):
                if block.__is_opened and block.type_ in types and (place is None or block.index < place):
                    return block
            place = None
            parent = parent.__parent
        return None

    def _previous_deep_traversed_port(self, isOpened: bool, *types: BlockType) -> "Block":
        parent = self.parent
        cur_parent = parent
        while cur_parent is not None:
            end = (self.index - 1) if cur_parent is parent else (cur_parent.count - 1)
            for i in range(end, -1, -1):
                prev_block = cur_parent[i]
                if prev_block.has_type(*types) and prev_block.is_opened == isOpened:
                    return prev_block
            cur_parent = cur_parent.parent
        return None

    def get_previous_sibling(self, *types: BlockType) -> "Block":
        if self.__parent is None or self.__parent._child_types.isdisjoint(types):
            return None
        blocks = self.__parent._ContainerBlock__child_blocks
        for i in range(self.index - 1, -1, -1):
            if blocks[i].type_ in types:
                return blocks[i]
        return None

    def get_right_indentation(self, txtLine: str, start: int) -> str:

        if start >= len(txtLine):
            return ""

        cur_position = len(txtLine) - 1
        while cur_position >= start and self.is_indentation_char(txtLine[cur_position]):
            cur_position -= 1

        length = (len(txtLine) - 1) - cur_position
        return txtLine[cur_position + 1:cur_position + 1 + length] if length > 0 else ""

    def get_topmost_parent(self, type: BlockType, isOpened: bool) -> "ContainerBlock":
        last_successfull = None

        cur_parent = self.__parent
        while cur_parent is not None:
            if cur_parent.type_ == type and cur_parent.is_opened == isOpened:
                last_successfull = cur_parent
            cur_parent = cur_parent.parent

        return last_successfull

    def has_type(self, *types: BlockType) -> bool:
        for type_ in types:
            if self.type_ == type_:
                return True
        return False

    @property
    def indentation(self) -> int:
        return self.opening_indentation_length

    @property
    def index(self) -> int:
        if self.__parent is None:
            return -1
        blocks = self.__parent._ContainerBlock__child_blocks
        i = min(self._place, len(blocks) - 1)
        while i >= 0 and blocks[i] is not self:
            i -= 1
        if i >= 0:
            self._place = i
        return i

    def invert(self) -> None:
        if self.__is_opened:
            self.close()
        else:
            self.open()

    def invert_parents(self, type: BlockType) -> None:
        cur_parent = self.__parent
        while cur_parent is not None:
            if cur_parent.type_ == type:
                cur_parent.invert()
            cur_parent = cur_parent.parent

    @property
    def is_first_child(self) -> bool:
        return self.parent is not None and self.parent[0] is self

    @property
    def is_in_list(self) -> bool:
        return self.get_parent(BlockType.BulletListItem, BlockType.OrderedListItem) is not None

    @property
    def is_in_quote(self) -> bool:
        return self.get_parent(BlockType.Quote) is not None

    def is_indentation_char(self, c: str) -> bool:
        return c == " " or c == "\t"

    @property
    def is_last_child(self) -> bool:
        return self.parent is not None and self.parent[self.parent.count - 1] is self

    @property
    def is_opened(self) -> bool:
        return self.__is_opened

    def is_opening_char(self, c: str) -> bool:
        return False

    @property
    def length(self) -> int:
        return (len(self.__opening_indentation)
                + len(self.__opening)
                + len(self.__content_line)
                + len(self.__closing)
                + len(self.__closing_indentation))

    @property
    def next_sibling(self) -> "Block":
        next_index = self.index + 1
        return self.parent[next_index] if next_index < self.parent.count else None

    def open(self) -> None:
        if not self.__is_opened:
            self.__is_opened = True
            if self.__parent is not None and not self._open_children:
                _fast_blocks.opened(self)

    def open_parents(self, type: BlockType) -> None:
        cur_parent = self.__parent
        while cur_parent is not None:
            if cur_parent.type_ == type:
                cur_parent.open()
            cur_parent = cur_parent.parent

    @property
    def opening(self) -> str:
        return self.__opening

    @property
    def opening_indentation(self) -> str:
        return self.__opening_indentation

    @opening_indentation.setter
    def opening_indentation(self, value: str) -> None:
        self.__opening_indentation = value

    @property
    def opening_indentation_length(self) -> int:
        from aspose.words_foss.rw.markdown import markdownutil

        return markdownutil.get_length(self.__opening_indentation)

    @property
    def opening_length(self) -> int:
        from aspose.words_foss.rw.markdown import markdownutil

        return markdownutil.get_length(self.__opening)

    @property
    def opening_search_limit(self) -> int:
        return 2147483647

    @property
    def parent(self) -> "ContainerBlock":
        return self.__parent

    @parent.setter
    def parent(self, value: "ContainerBlock") -> None:
        self.__parent = value

    def parse(self, txtLine: str, start: int) -> bool:
        if txtLine is None:
            return False

        self.__opening_indentation = self.get_left_indentation(txtLine, start)

        opening_start = start + len(self.__opening_indentation)
        self.__opening = self.get_opening(txtLine, opening_start)

        content_start = opening_start + len(self.__opening)

        self.__closing_indentation = self.get_right_indentation(txtLine, content_start)

        closing_end = (len(txtLine) - 1) - len(self.__closing_indentation)
        # Every Closing MUST have a corresponding Opening.
        if stringutil.has_chars(self.__opening) or self.allow_closing_without_opening:
            self.__closing = self.get_closing(txtLine, content_start, closing_end)
        else:
            self.__closing = ""

        content_end = closing_end - len(self.__closing)

        # If there is no Closing, then there is no closing indentation
        # and thus whole ending of the text actually belongs to a content of the block.
        if not stringutil.has_chars(self.__closing):
            self.__closing_indentation = ""
            content_end = len(txtLine) - 1

        self.__content_line = self.get_content(txtLine, content_start, content_end)

        return True

    @property
    def previous_sibling(self) -> "Block":
        prev_index = self.index - 1
        return None if prev_index < 0 else self.parent[prev_index]

    def remove(self) -> None:
        if self.parent is not None:
            self.parent.remove(self)

    def remove_all_parts(self) -> None:
        self.__opening_indentation = None
        self.__opening = None
        self.__content_line = None
        self.__closing = None
        self.__closing_indentation = None

    def resolve_whitespaces_and_line_breaks(self) -> str:
        from aspose.words_foss.rw.markdown import markdownutil

        document = self.document
        soft_line_break_character = (
            MarkdownLoadOptions.DefaultSoftLineBreakCharacter
            if document.load_options is None
            else document.load_options.soft_line_break_character
        )

        return markdownutil.resolve_whitespaces_and_line_breaks(self, soft_line_break_character)

    @property
    def text(self) -> str:
        return self.content_line

    def to_string(self) -> str:
        is_opened = "opened" if self.__is_opened else "closed"
        return "{0}:{1} {{Text:{2}}} {{Opening:{3}}} {{ContentLine:{4}}}".format(
            self.type_.name,
            is_opened,
            self.text or "",
            self.__opening or "",
            self.__content_line or "",
        )

    def __str__(self) -> str:
        return self.to_string()

    @abstractmethod
    def try_append(self, block: "Block") -> bool:
        raise NotImplementedError

    @abstractmethod
    def try_parse(self, txtLine: str, start: int) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def type_(self) -> BlockType:
        raise NotImplementedError

    def write(self, context: "MarkdownReaderContext") -> None:
        if len(self.text) == 0:
            return

        text = self.resolve_whitespaces_and_line_breaks()
        context.write_text(text)