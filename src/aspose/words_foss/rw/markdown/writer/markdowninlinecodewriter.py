from __future__ import annotations
from aspose.foundation.base import debug
from aspose.words_foss.model.text.inlinehelper import get_character_style
from aspose.words_foss.rw.markdown.markdownutil import InlineCodeStyleName
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.rw.markdown.inlinecodedelimiter import InlineCodeDelimiter
    from aspose.words_foss.rw.markdown.writer.markdownemphasiswriterstate import MarkdownEmphasisWriterState
    from aspose.words_foss.rw.markdown.markdownutil import get_number_after_substring
    from aspose.words_foss.rw.txt.writer.txtcontentlines import TxtContentLines
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    InlineCodeDelimiter = _lazy_import(globals(), 'InlineCodeDelimiter', 'aspose.words_foss.rw.markdown.inlinecodedelimiter', 'InlineCodeDelimiter')
    MarkdownEmphasisWriterState = _lazy_import(globals(), 'MarkdownEmphasisWriterState', 'aspose.words_foss.rw.markdown.writer.markdownemphasiswriterstate', 'MarkdownEmphasisWriterState')
    get_number_after_substring = _lazy_import(globals(), 'get_number_after_substring', 'aspose.words_foss.rw.markdown.markdownutil', 'get_number_after_substring')


class MarkdownInlineCodeWriter:
    def __init__(self, contentLines: TxtContentLines, src: IInline) -> None:

        self.__content_lines: TxtContentLines = contentLines
        self.__delimiter: str = None
        self.__state: MarkdownEmphasisWriterState = MarkdownEmphasisWriterState.None_
        self.__is_opened: bool = False
        self.__is_emphasized: bool = (src is not None) and (
            InlineCodeStyleName in get_character_style(src).name
        )

    def close(self) -> None:
        # If text ends with the same character as InlineCode delimiter, then we need to escape this character
        # with space to avoid it to be a part of the closing sequence of the InlineCode delimiter.
        self.write_escaping()
        self.current_line.append(self.delimiter)

        self.__state = MarkdownEmphasisWriterState.None_
        self.__is_opened = False

    @property
    def current_line(self) -> StringBuilder:
        return self.__content_lines.current_line

    @property
    def delimiter(self) -> str:
        return (
            self.__delimiter
            if stringutil.has_chars(self.__delimiter)
            else str(InlineCodeDelimiter.Character)
        )

    @property
    def is_opened(self) -> bool:
        return self.__is_opened

    @is_opened.setter
    def is_opened(self, value: bool) -> None:
        self.__is_opened = value

    def open(self) -> None:
        # If text ends with the same character as InlineCode delimiter, then we need to escape this character
        # with space to avoid it to be a part of the opening sequence of the InlineCode delimiter.
        self.write_escaping()

        # If current content line consists of the only whitespace characters,
        # we need to preserve them in Markdown by moving inside the InlineCode.
        position = (
            0
            if stringutil.contains_only_whitespaces(self.current_line)
            else self.current_line.length
        )
        self.current_line.insert(position, self.delimiter)
        self.__is_opened = True

    @property
    def state(self) -> MarkdownEmphasisWriterState:
        return self.__state

    @state.setter
    def state(self, value: MarkdownEmphasisWriterState) -> None:
        self.__state = value

    def update_delimiter(self, styleName: str) -> None:
        delimiter_length = (
            max(get_number_after_substring(styleName, InlineCodeStyleName), 1)
            if styleName != ""
            else 1
        )
        self.__delimiter = InlineCodeDelimiter.Character * delimiter_length

    def update_state(self, inline: IInline) -> None:
        style_name = get_character_style(inline).name if inline is not None else ""

        is_emphasized = InlineCodeStyleName in style_name
        if self.__is_emphasized == is_emphasized:
            self.__state = MarkdownEmphasisWriterState.None_
        else:
            self.__state = (
                MarkdownEmphasisWriterState.Opening
                if is_emphasized
                else MarkdownEmphasisWriterState.Closing
            )

        # If a new InlineCode is starting, then we need to update writer's delimiter
        # with a new number of delimiter characters.
        if self.__state == MarkdownEmphasisWriterState.Opening:
            self.update_delimiter(style_name)

        self.__is_emphasized = is_emphasized

    def write_escaping(self) -> None:
        line = self.current_line
        if line.length > 0 and line[line.length - 1] == self.delimiter[0]:
            line.append(" ")