from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.rw.markdown.flankingtype import FlankingType
    from aspose.words_foss.rw.markdown.inlinecodedelimiter import InlineCodeDelimiter
    from aspose.words_foss.rw.markdown.inlinecontainerblock import InlineContainerBlock
    from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
    from aspose.words_foss.rw.markdown.writer.markdownemphasiswriterstate import MarkdownEmphasisWriterState
    from aspose.words_foss.rw.markdown.markdownutil import get_flanking_type
    from aspose.words_foss.rw.txt.writer.txtcontentlines import TxtContentLines
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    InlineCodeDelimiter = _lazy_import(globals(), 'InlineCodeDelimiter', 'aspose.words_foss.rw.markdown.inlinecodedelimiter', 'InlineCodeDelimiter')
    InlineContainerBlock = _lazy_import(globals(), 'InlineContainerBlock', 'aspose.words_foss.rw.markdown.inlinecontainerblock', 'InlineContainerBlock')
    MarkdownEmphasisWriterState = _lazy_import(globals(), 'MarkdownEmphasisWriterState', 'aspose.words_foss.rw.markdown.writer.markdownemphasiswriterstate', 'MarkdownEmphasisWriterState')
    get_flanking_type = _lazy_import(globals(), 'get_flanking_type', 'aspose.words_foss.rw.markdown.markdownutil', 'get_flanking_type')


class MarkdownEmphasisWriterBase:
    def __init__(self, contentLines: TxtContentLines) -> None:
        self.UseHtmlSyntax: bool = False
        self._is_emphasized: bool = False
        self.__content_lines: TxtContentLines = contentLines
        self.__opening_line_index: int = -1
        self.__opening_position: int = 0
        self.__state: MarkdownEmphasisWriterState = MarkdownEmphasisWriterState.None_

    def close(self) -> None:
        line_index = self.current_line_index
        line = self.current_line

        # There should not be whitespace characters before closing delimiters,
        # so find the position where to insert.
        position = stringutil.last_index_of_non_whitespace(line)
        while position == -1 and line_index > 0:
            line_index -= 1
            line = self.__content_lines[line_index]
            position = stringutil.last_index_of_non_whitespace(line)
        position += 1

        line.insert(position, self.close_delimiter)
        self.__opening_line_index = -1
        self.state = MarkdownEmphasisWriterState.None_

    @property
    def close_delimiter(self) -> str:
        raise NotImplementedError

    def compare_to(self, other: MarkdownEmphasisWriterBase) -> int:
        if self is not other:
            if self.__opening_line_index < other.__opening_line_index:
                return -1

            if self.__opening_line_index > other.__opening_line_index:
                return 1

            if self.__opening_position < other.__opening_position:
                return -1

            if self.__opening_position > other.__opening_position:
                return 1

        return 0

    @property
    def current_line(self) -> StringBuilder:
        return self.__content_lines.current_line

    @property
    def current_line_index(self) -> int:
        return self.__content_lines.current_line_index

    @property
    def delimiter(self) -> str:
        raise NotImplementedError

    def get_is_emphasized(self, src: IRunAttrSource) -> bool:
        raise NotImplementedError

    def get_string(self) -> str:
        return f"{self.delimiter}, {self.current_line_index}:{self.current_line.length}"

    @property
    def is_opened(self) -> bool:
        return self.__opening_line_index != -1

    @property
    def is_pending_for_opening(self) -> bool:
        return self.state == MarkdownEmphasisWriterState.Opening and not self.is_opened

    @is_pending_for_opening.setter
    def is_pending_for_opening(self, value: bool) -> None:
        self.__opening_line_index = -1
        self.state = (
            MarkdownEmphasisWriterState.Opening
            if value
            else MarkdownEmphasisWriterState.None_
        )

    def is_same_delimiter_char(self, emphasis: MarkdownEmphasisWriterBase) -> bool:
        return self.delimiter[0] == emphasis.delimiter[0]

    def is_sibling(self, emphasis: MarkdownEmphasisWriterBase) -> bool:
        if self.__opening_line_index != emphasis.__opening_line_index:
            return False

        if self.__opening_position < emphasis.__opening_position:
            return (self.__opening_position + len(self.delimiter)) == emphasis.__opening_position
        return (emphasis.__opening_position + len(emphasis.delimiter)) == self.__opening_position

    def open(self) -> None:
        # Check if the current line starts with whitespace characters,
        # then wrap it into InlineCode to preserve in exported markdown paragraph.
        if self.current_line.length > 0 and stringutil.contains_only_whitespaces(self.current_line):
            self.current_line.insert(0, InlineCodeDelimiter.Character)
            self.current_line.append(InlineCodeDelimiter.Character)

        self.write_delimiter()

    @property
    def opening_flanking(self) -> FlankingType:

        prev_char_idx = self.__opening_position - 1
        next_char_idx = self.__opening_position + len(self.delimiter)

        line = self.__content_lines[self.__opening_line_index]
        prev_char = InlineContainerBlock.LineSeparator if prev_char_idx < 0 else line[prev_char_idx]
        next_char = line[next_char_idx] if next_char_idx < line.length else InlineContainerBlock.LineSeparator

        return get_flanking_type(prev_char, next_char)

    def replace_opening(self, value: str) -> None:
        if self.is_opened:
            line = self.__content_lines[self.__opening_line_index]
            line.remove(self.__opening_position, len(value))
            line.insert(self.__opening_position, value)

    @property
    def state(self) -> MarkdownEmphasisWriterState:
        return self.__state

    @state.setter
    def state(self, value: MarkdownEmphasisWriterState) -> None:
        self.__state = value

    def swap(self, emphasis: MarkdownEmphasisWriterBase) -> bool:
        if emphasis is None:
            return False

        if not (self.is_opened and emphasis.is_opened):
            return False

        # Note, this operation is safe only for sibling emphases.
        # Otherwise, it can invalidate other inner emphases.
        if not self.is_sibling(emphasis):
            return False

        left = self if self.compare_to(emphasis) < 0 else emphasis
        right = emphasis if left is self else self

        # The emphases are sibling, so they are located at the same content line.
        line = self.__content_lines[right.__opening_line_index]

        # First replace RIGHT emphasis delimiter.
        line.remove(right.__opening_position, len(right.delimiter))
        line.insert(right.__opening_position, left.delimiter)

        # Then replace LEFT emphasis delimiter.
        line.remove(left.__opening_position, len(left.delimiter))
        line.insert(left.__opening_position, right.delimiter)

        # Swap positions within lines.
        tmp = left.__opening_position
        left.__opening_position = right.__opening_position
        right.__opening_position = tmp

        return True

    def switch_to_underscore(self) -> bool:
        return False

    def update_state(self, src: IRunAttrSource) -> None:
        is_emphasized = self.get_is_emphasized(src)

        if is_emphasized == self._is_emphasized and not self.is_pending_for_opening:
            self.state = MarkdownEmphasisWriterState.None_
        else:
            self.state = (
                MarkdownEmphasisWriterState.Opening
                if is_emphasized
                else MarkdownEmphasisWriterState.Closing
            )

        self._is_emphasized = is_emphasized

    def write_delimiter(self) -> None:
        self.__opening_line_index = self.current_line_index
        self.__opening_position = self.current_line.length
        self.current_line.append(self.delimiter)