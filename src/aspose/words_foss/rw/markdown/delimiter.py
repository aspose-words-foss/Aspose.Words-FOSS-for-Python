from __future__ import annotations

import copy
import keyword
from typing import TYPE_CHECKING

from aspose.words_foss.rw.markdown.ilinkedlistnode import ILinkedListNode
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.delimiterpriority import DelimiterPriority
    from aspose.words_foss.rw.markdown.delimitertype import DelimiterType
    from aspose.words_foss.rw.markdown.flankingtype import FlankingType
    from aspose.words_foss.rw.markdown.linkedlist import LinkedList
else:
    DelimiterType = _lazy_import(globals(), 'DelimiterType', 'aspose.words_foss.rw.markdown.delimitertype', 'DelimiterType')
    FlankingType = _lazy_import(globals(), 'FlankingType', 'aspose.words_foss.rw.markdown.flankingtype', 'FlankingType')

if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.delimiterrun import DelimiterRun


class Delimiter(ILinkedListNode):
    def __init__(self, delimiterRun: "DelimiterRun", offset: int, maxLength: int) -> None:
        from aspose.words_foss.rw.markdown import markdownutil


        self.__next_node: ILinkedListNode = None
        self.__prev_node: ILinkedListNode = None
        self.__index: int = -2147483648
        self.__secondary_index: int = 0
        self.__linked_delimiter: Delimiter = None
        self.__start: int = 0
        self.__end: int = 0
        self.__text: str = ""
        self.__flanking_type: FlankingType = FlankingType.None_

        self.start = delimiterRun.start + offset
        self.end = (self.start + self.calculate_length(delimiterRun, offset, maxLength)) - 1

        self.__text = delimiterRun.text
        self.__flanking_type = markdownutil.get_flanking_type(self.prev_char, self.next_char)

    def __str__(self) -> str:
        return self.to_string()

    def calculate_length(self, delimiterRun: "DelimiterRun", offset: int, maxLength: int) -> int:
        opening = delimiterRun.opening
        if offset < 0:
            raise IndexError("Index was outside the bounds of the array.")

        delimiter_char = opening[offset]

        min_length = min(len(opening) - offset, maxLength)

        length = 0
        while length < min_length and opening[offset + length] == delimiter_char:
            length += 1

        return length

    @property
    def can_be_closing(self) -> bool:
        raise NotImplementedError

    def can_be_opening_for(self, other: Delimiter) -> bool:
        raise NotImplementedError

    def clone(self) -> Delimiter:
        lhs = copy.copy(self)
        lhs.linked_delimiter = None

        # Reset index for linked list.
        lhs.mark_as_removed()

        return lhs

    def cut(self, newLength: int) -> Delimiter:
        if newLength >= self.length:
            return None


        remained_delimiter = self.clone()

        if self.is_opening:
            remained_delimiter.end -= newLength
            self.start = remained_delimiter.end + 1
        else:
            remained_delimiter.start += newLength
            self.end = remained_delimiter.start - 1

        return remained_delimiter

    @property
    def end(self) -> int:
        return self.__end

    @end.setter
    def end(self, value: int) -> None:
        self.__end = value

    @property
    def flanking_type(self) -> FlankingType:
        return self.__flanking_type

    def get_link_text_closing(self) -> Delimiter:
        if self.prev_node is None:
            return None

        link_text_closing = self.prev_node
        if link_text_closing.type_ != DelimiterType.LinkTextClosing:
            return None

        return link_text_closing if (link_text_closing.end + 1) == self.start else None

    def get_potential_closing_forward(self) -> Delimiter:
        if self.can_be_closing:
            return self

        cur_delimiter = self.next_node
        while cur_delimiter is not None:
            if cur_delimiter.can_be_closing:
                return cur_delimiter
            cur_delimiter = cur_delimiter.next_node

        return None

    def get_potential_opening_backward(self) -> Delimiter:
        cur_delimiter = self.prev_node
        while cur_delimiter is not None:
            if not self.is_not_included:
                if cur_delimiter.is_linked:
                    # Jump over linked delimiters with the same or greater priority.
                    if cur_delimiter.is_closing and (self.priority <= cur_delimiter.priority):
                        cur_delimiter = cur_delimiter.linked_delimiter
                else:
                    if cur_delimiter.can_be_opening_for(self):
                        return cur_delimiter

            cur_delimiter = cur_delimiter.prev_node

        return None

    @property
    def index(self) -> int:
        return self.__index

    @index.setter
    def index(self, value: int) -> None:
        self.__index = value

    def is_before(self, delimiter: Delimiter) -> bool:
        return self.end < delimiter.start

    @property
    def is_closing(self) -> bool:
        return self.linked_delimiter.is_before(self)

    @property
    def is_escaped(self) -> bool:
        from aspose.words_foss.rw.markdown import markdownutil

        return markdownutil.is_escaped(self.__text, self.start)

    @property
    def is_intraword(self) -> bool:
        from aspose.words_foss.rw.markdown import markdownutil

        return markdownutil.is_intraword(self.prev_char, self.next_char)

    @property
    def is_linked(self) -> bool:
        return self.linked_delimiter is not None

    @property
    def is_not_included(self) -> bool:
        return self.__index == -2147483648

    @property
    def is_opening(self) -> bool:
        return self.is_before(self.linked_delimiter)

    @property
    def is_valid(self) -> bool:
        return True

    @property
    def length(self) -> int:
        return (self.end - self.start) + 1

    def link(self, other: Delimiter) -> Delimiter:
        # There can be a situation when we try to link delimiters and one of them is linked already.
        # The case is possible for FootnoteDelimiter, for example, as it has the same closing type, as LinkTextOpening.
        # In this case we first need to unlink such delimiters.
        if self.is_linked:
            self.un_link()
        if other.is_linked:
            other.un_link()

        self.linked_delimiter = other
        other.linked_delimiter = self

        min_length = min(self.length, other.length)

        remained_delimiter = self.cut(min_length)
        if remained_delimiter is not None:
            return remained_delimiter

        remained_delimiter = other.cut(min_length)
        if remained_delimiter is not None:
            return remained_delimiter

        return None

    @property
    def linked_delimiter(self) -> Delimiter:
        return self.__linked_delimiter

    @linked_delimiter.setter
    def linked_delimiter(self, value: Delimiter) -> None:
        self.__linked_delimiter = value

    def mark_as_removed(self) -> None:
        self.__index = -2147483648

    @property
    def max_linked_length(self) -> int:
        raise NotImplementedError

    def merge(self, other: Delimiter) -> None:

        # It is allowed to merge only unlinked sibling delimiters.
        if self.is_linked or other.is_linked:
            return

        if (self.end + 1) == other.start:
            self.end = other.end
            other.mark_as_removed()

        if (self.start - 1) == other.end:
            self.start = other.start
            other.mark_as_removed()

    @property
    def next_char(self) -> str:
        from aspose.words_foss.rw.markdown.inlinecontainerblock import InlineContainerBlock

        index = self.end + 1
        if index < len(self.__text):
            if index < 0:
                raise IndexError("Index was outside the bounds of the array.")
            return self.__text[index]
        return InlineContainerBlock.LineSeparator

    @property
    def next_node(self) -> ILinkedListNode:
        return self.__next_node

    @next_node.setter
    def next_node(self, value: ILinkedListNode) -> None:
        self.__next_node = value

    @property
    def prev_char(self) -> str:
        from aspose.words_foss.rw.markdown.inlinecontainerblock import InlineContainerBlock

        if self.start > 0:
            return self.__text[self.start - 1]
        return InlineContainerBlock.LineSeparator

    @property
    def prev_node(self) -> ILinkedListNode:
        return self.__prev_node

    @prev_node.setter
    def prev_node(self, value: ILinkedListNode) -> None:
        self.__prev_node = value

    @property
    def priority(self) -> DelimiterPriority:
        raise NotImplementedError

    @property
    def secondary_index(self) -> int:
        return self.__secondary_index

    @secondary_index.setter
    def secondary_index(self, value: int) -> None:
        self.__secondary_index = value

    def split(self, delimiters: LinkedList) -> None:
        if not self.is_linked:
            return

        is_opening = self.is_opening
        opening = self if is_opening else self.linked_delimiter
        closing = self.linked_delimiter if is_opening else self

        while opening.is_linked and (opening.length > self.max_linked_length):
            # Split opening delimiter.
            delimiters.move_object_safe(opening)
            opening = opening.cut(self.max_linked_length)
            delimiters.insert(opening)

            # Split closing delimiter.
            delimiters.move_object_safe(closing)
            closing = closing.cut(self.max_linked_length)
            delimiters.append(closing)

            # Link remained delimiters together.
            if opening.can_be_opening_for(closing):
                opening.link(closing)
            else:
                if opening.prev_node is not None:
                    opening.merge(opening.prev_node)

                if closing.next_node is not None:
                    closing.merge(closing.next_node)

            delimiters.move_object_safe(closing)

    @property
    def start(self) -> int:
        return self.__start

    @start.setter
    def start(self, value: int) -> None:
        self.__start = value

    @property
    def text(self) -> str:
        return self.__text

    def to_block(self) -> Block:
        raise NotImplementedError

    def to_string(self) -> str:
        def member_text(member) -> str:
            name = member.name
            if name.endswith("_") and keyword.iskeyword(name[:-1]):
                return name[:-1]
            return name

        is_linked = "true" if self.is_linked else "false"
        return ("{" + member_text(self.type_) + "}["
                + str(self.start) + ":" + str(self.end)
                + "], Length=" + str(self.length)
                + ", Flanking=" + member_text(self.flanking_type)
                + ", IsLinked=" + is_linked)

    @property
    def type_(self) -> DelimiterType:
        raise NotImplementedError

    def un_link(self) -> None:

        is_opening = self.is_opening
        opening = self if is_opening else self.linked_delimiter
        closing = self.linked_delimiter if is_opening else self

        if opening.prev_node is not None:
            opening.merge(opening.prev_node)

        if closing.next_node is not None:
            closing.merge(closing.next_node)

        opening.linked_delimiter = None
        closing.linked_delimiter = None

    @property
    def unlink_priority(self) -> DelimiterPriority:
        raise NotImplementedError