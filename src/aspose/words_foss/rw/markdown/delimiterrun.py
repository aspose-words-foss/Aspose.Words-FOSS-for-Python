from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.markdown.block import Block
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown import markdownutil
    from aspose.words_foss.rw.markdown.asteriskdelimiter import AsteriskDelimiter
    from aspose.words_foss.rw.markdown.autolinkclosingdelimiter import AutoLinkClosingDelimiter
    from aspose.words_foss.rw.markdown.autolinkopeningdelimiter import AutoLinkOpeningDelimiter
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.delimiter import Delimiter
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.rw.markdown.footnoteopeningdelimiter import FootnoteOpeningDelimiter
    from aspose.words_foss.rw.markdown.imagedescriptionopeningdelimiter import ImageDescriptionOpeningDelimiter
    from aspose.words_foss.rw.markdown.inlinecodedelimiter import InlineCodeDelimiter
    from aspose.words_foss.rw.markdown.linkdestinationclosingdelimiter import LinkDestinationClosingDelimiter
    from aspose.words_foss.rw.markdown.linkdestinationopeningdelimiter import LinkDestinationOpeningDelimiter
    from aspose.words_foss.rw.markdown.linktextclosingdelimiter import LinkTextClosingDelimiter
    from aspose.words_foss.rw.markdown.linktextopeningdelimiter import LinkTextOpeningDelimiter
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
    from aspose.words_foss.model.loading.markdownloadoptions import MarkdownLoadOptions
    from aspose.words_foss.rw.markdown.strikethroughdelimiter import StrikeThroughDelimiter
    from aspose.words_foss.rw.markdown.underlinedelimiter import UnderlineDelimiter
    from aspose.words_foss.rw.markdown.underscoredelimiter import UnderscoreDelimiter
else:
    markdownutil = _lazy_import(globals(), 'markdownutil', 'aspose.words_foss.rw.markdown', 'markdownutil')
    AsteriskDelimiter = _lazy_import(globals(), 'AsteriskDelimiter', 'aspose.words_foss.rw.markdown.asteriskdelimiter', 'AsteriskDelimiter')
    AutoLinkClosingDelimiter = _lazy_import(globals(), 'AutoLinkClosingDelimiter', 'aspose.words_foss.rw.markdown.autolinkclosingdelimiter', 'AutoLinkClosingDelimiter')
    AutoLinkOpeningDelimiter = _lazy_import(globals(), 'AutoLinkOpeningDelimiter', 'aspose.words_foss.rw.markdown.autolinkopeningdelimiter', 'AutoLinkOpeningDelimiter')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    FootnoteOpeningDelimiter = _lazy_import(globals(), 'FootnoteOpeningDelimiter', 'aspose.words_foss.rw.markdown.footnoteopeningdelimiter', 'FootnoteOpeningDelimiter')
    ImageDescriptionOpeningDelimiter = _lazy_import(globals(), 'ImageDescriptionOpeningDelimiter', 'aspose.words_foss.rw.markdown.imagedescriptionopeningdelimiter', 'ImageDescriptionOpeningDelimiter')
    InlineCodeDelimiter = _lazy_import(globals(), 'InlineCodeDelimiter', 'aspose.words_foss.rw.markdown.inlinecodedelimiter', 'InlineCodeDelimiter')
    LinkDestinationClosingDelimiter = _lazy_import(globals(), 'LinkDestinationClosingDelimiter', 'aspose.words_foss.rw.markdown.linkdestinationclosingdelimiter', 'LinkDestinationClosingDelimiter')
    LinkDestinationOpeningDelimiter = _lazy_import(globals(), 'LinkDestinationOpeningDelimiter', 'aspose.words_foss.rw.markdown.linkdestinationopeningdelimiter', 'LinkDestinationOpeningDelimiter')
    LinkTextClosingDelimiter = _lazy_import(globals(), 'LinkTextClosingDelimiter', 'aspose.words_foss.rw.markdown.linktextclosingdelimiter', 'LinkTextClosingDelimiter')
    LinkTextOpeningDelimiter = _lazy_import(globals(), 'LinkTextOpeningDelimiter', 'aspose.words_foss.rw.markdown.linktextopeningdelimiter', 'LinkTextOpeningDelimiter')
    MarkdownBlockLevel = _lazy_import(globals(), 'MarkdownBlockLevel', 'aspose.words_foss.rw.markdown.markdownblocklevel', 'MarkdownBlockLevel')
    StrikeThroughDelimiter = _lazy_import(globals(), 'StrikeThroughDelimiter', 'aspose.words_foss.rw.markdown.strikethroughdelimiter', 'StrikeThroughDelimiter')
    UnderlineDelimiter = _lazy_import(globals(), 'UnderlineDelimiter', 'aspose.words_foss.rw.markdown.underlinedelimiter', 'UnderlineDelimiter')
    UnderscoreDelimiter = _lazy_import(globals(), 'UnderscoreDelimiter', 'aspose.words_foss.rw.markdown.underscoredelimiter', 'UnderscoreDelimiter')


class DelimiterRun(Block):
    __text: str
    __delimiters: list[Delimiter]
    __load_options: MarkdownLoadOptions

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, loadOptions: MarkdownLoadOptions, /) -> None: ...
    def __init__(self, loadOptions: MarkdownLoadOptions = ..., /) -> None:
        super().__init__()
        self.__text: str = None
        self.__delimiters: list[Delimiter] = None
        self.__load_options: MarkdownLoadOptions = None if loadOptions is ... else loadOptions
        self.__start: int = 0

    @property
    def block_level(self) -> MarkdownBlockLevel:
        return MarkdownBlockLevel.None_

    @property
    def delimiters(self) -> list[Delimiter]:
        if self.__delimiters is None:
            self.__delimiters = []
            offset = 0
            while offset < len(self.opening):
                delimiter = self.get_delimiter(offset)
                offset += delimiter.length

                self.__delimiters.append(delimiter)

        return self.__delimiters

    def get_closing(self, txtLine: str, start: int, end: int) -> str:
        return ""

    def get_content(self, txtLine: str, start: int, end: int) -> str:
        return ""

    def get_delimiter(self, offset: int) -> Delimiter:
        delimiter_char = self.opening[offset]
        if delimiter_char == AsteriskDelimiter.Character:
            return AsteriskDelimiter(self, offset)

        if delimiter_char == UnderscoreDelimiter.Character:
            return UnderscoreDelimiter(self, offset)

        if delimiter_char == StrikeThroughDelimiter.Character:
            return StrikeThroughDelimiter(self, offset)

        if delimiter_char == UnderlineDelimiter.Character:
            return UnderlineDelimiter(self, offset)

        if delimiter_char == InlineCodeDelimiter.Character:
            return InlineCodeDelimiter(self, offset)

        if delimiter_char == AutoLinkOpeningDelimiter.Character:
            return AutoLinkOpeningDelimiter(self, offset)

        if delimiter_char == AutoLinkClosingDelimiter.Character:
            return AutoLinkClosingDelimiter(self, offset)

        if delimiter_char == LinkTextOpeningDelimiter.Character:
            return LinkTextOpeningDelimiter(self, offset)

        if delimiter_char == LinkTextClosingDelimiter.Character:
            return LinkTextClosingDelimiter(self, offset)

        if delimiter_char == LinkDestinationOpeningDelimiter.Character:
            return LinkDestinationOpeningDelimiter(self, offset)

        if delimiter_char == LinkDestinationClosingDelimiter.Character:
            return LinkDestinationClosingDelimiter(self, offset)

        if delimiter_char == ImageDescriptionOpeningDelimiter.Character:
            return ImageDescriptionOpeningDelimiter(self, offset)

        if delimiter_char == FootnoteOpeningDelimiter.Character:
            return FootnoteOpeningDelimiter(self, offset)

        raise ArgumentOutOfRangeException(f"Unexpected delimiter character '{delimiter_char}'.")

    def get_right_indentation(self, txtLine: str, start: int) -> str:
        return ""

    @property
    def is_escaped(self) -> bool:
        return markdownutil.is_escaped(self.__text, self.start)

    @property
    def is_import_underline_formatting(self) -> bool:
        return (self.__load_options is not None) and self.__load_options.import_underline_formatting

    def is_indentation_char(self, c: str) -> bool:
        return not self.is_opening_char(c)

    def is_opening_char(self, c: str) -> bool:
        return ((c == AsteriskDelimiter.Character) or
                (c == UnderscoreDelimiter.Character) or
                (c == StrikeThroughDelimiter.Character) or
                # WORDSNET-27318 A new option is implemented to control over the Underline formatting.
                ((c == UnderlineDelimiter.Character) and self.is_import_underline_formatting) or
                (c == InlineCodeDelimiter.Character) or
                (c == AutoLinkOpeningDelimiter.Character) or
                (c == AutoLinkClosingDelimiter.Character) or
                (c == LinkTextOpeningDelimiter.Character) or
                (c == LinkTextClosingDelimiter.Character) or
                (c == LinkDestinationOpeningDelimiter.Character) or
                (c == LinkDestinationClosingDelimiter.Character) or
                (c == ImageDescriptionOpeningDelimiter.Character) or
                (c == FootnoteOpeningDelimiter.Character))

    @property
    def start(self) -> int:
        return self.__start

    @start.setter
    def start(self, value: int) -> None:
        self.__start = value

    @property
    def text(self) -> str:
        return self.__text

    def to_string(self) -> str:
        return self.opening

    def __str__(self) -> str:
        return self.to_string()

    def try_append(self, block: Block) -> bool:
        return False

    def try_parse(self, txtLine: str, start: int) -> bool:
        if not self.parse(txtLine, start):
            return False

        self.__text = txtLine

        if len(self.opening) == 0:
            return False

        self.start = start + len(self.opening_indentation)

        # Delimiter run cannot be escaped, except of InlineCode closing.
        return (not self.is_escaped or (txtLine[self.start] == InlineCodeDelimiter.Character))

    @property
    def type_(self) -> BlockType:
        return BlockType.DelimiterRun