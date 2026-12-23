from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.rw.markdown.containerblock import ContainerBlock
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blockaction import BlockAction
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from dotnet.globalization import CompareOptions
    from dotnet.globalization import CultureInfo
    from aspose.words_foss.rw.markdown.endoflineblock import EndOfLineBlock
    from aspose.words_foss.rw.markdown.footnotereferenceblock import FootnoteReferenceBlock
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
    from aspose.words_foss.rw.markdown.markdownutil import index_of_non_whitespace
else:
    BlockAction = _lazy_import(globals(), 'BlockAction', 'aspose.words_foss.rw.markdown.blockaction', 'BlockAction')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    CompareOptions = _lazy_import(globals(), 'CompareOptions', 'dotnet.globalization', 'CompareOptions')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    EndOfLineBlock = _lazy_import(globals(), 'EndOfLineBlock', 'aspose.words_foss.rw.markdown.endoflineblock', 'EndOfLineBlock')
    FootnoteReferenceBlock = _lazy_import(globals(), 'FootnoteReferenceBlock', 'aspose.words_foss.rw.markdown.footnotereferenceblock', 'FootnoteReferenceBlock')
    MarkdownBlockLevel = _lazy_import(globals(), 'MarkdownBlockLevel', 'aspose.words_foss.rw.markdown.markdownblocklevel', 'MarkdownBlockLevel')
    index_of_non_whitespace = _lazy_import(globals(), 'index_of_non_whitespace', 'aspose.words_foss.rw.markdown.markdownutil', 'index_of_non_whitespace')

if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.reader.markdownreadercontext import MarkdownReaderContext


class FootnoteDefinitionBlock(ContainerBlock):
    __opening_delimiter: str = "[^"
    __closing_delimiter: str = "]:"

    def __init__(self) -> None:
        super().__init__()
        self.__closing_index: int = 0
        self.__content_index: int = 0

    @property
    def block_level(self) -> MarkdownBlockLevel:
        return MarkdownBlockLevel.Block

    def get_closing(self, txtLine: str, start: int, end: int) -> str:
        # The Closing is not allowed without Opening.
        if self.opening == "":
            return ""

        # The Closing index was calculated while getting RightIndentation.
        return "" if self.__closing_index == -1 else self.__closing_delimiter

    def get_content(self, txtLine: str, start: int, end: int) -> str:
        if self.opening == "":
            return ""

        if self.__closing_index == -1:
            return ""

        return txtLine[self.__content_index:self.__closing_index]

    def get_opening(self, txtLine: str, start: int) -> str:
        # Check the Opening fits in txtLine.
        if (start + len(self.__opening_delimiter)) > len(txtLine):
            return ""

        # The Opening of Footnote definition can be only at the very first position of the specified offset in txtLine.
        if CultureInfo.invariant_culture.compare_info.index_of(txtLine, self.__opening_delimiter, start, len(self.__opening_delimiter), CompareOptions.None_) == -1:
            return ""

        self.__content_index = start + len(self.__opening_delimiter)

        return self.__opening_delimiter

    def get_right_indentation(self, txtLine: str, start: int) -> str:
        if self.opening == "":
            return ""

        self.__closing_index = CultureInfo.invariant_culture.compare_info.index_of(txtLine, self.__closing_delimiter, self.__content_index, CompareOptions.None_)
        if self.__closing_index == -1:
            return ""

        # We mimic GitLab, so all whitespaces after Closing sequence ]: are considered as Closing (right) indentation.
        indent_start = self.__closing_index + len(self.__closing_delimiter)
        indent_end = index_of_non_whitespace(txtLine, indent_start, len(txtLine) - 1)
        if indent_end <= indent_start:
            return ""

        return txtLine[indent_start:indent_end]

    @property
    def opening_search_limit(self) -> int:
        return len(self.__opening_delimiter)

    @property
    def reference(self) -> str:
        return self.content_line

    def try_append(self, block: Block) -> bool:

        block_type = block.type_
        if block_type == BlockType.FootnoteDefinition:
            self.close()
            return False

        if block_type == BlockType.IndentedCode:
            # IN. We mimic GitLab and there cannot be IndentedCode in FootnoteDefinition only at the very first line.
            # Also note, that in order to fall under the Footnote,
            # the paragraphs (and IndentedCode), starting from the second one, must be indented.
            if self.is_empty or (block.content_line_indentation_length <= self.MaxIndentationLength):
                block.action = BlockAction.Exclude
                return False

            self.add(block)
            return True

        # We don't want BlankLines in our tree.
        self.add(EndOfLineBlock() if block_type == BlockType.BlankLine else block)
        return True

    def try_parse(self, txtLine: str, start: int) -> bool:
        if not self.parse(txtLine, start):
            return False

        if (self.opening == "") or (self.closing == ""):
            return False

        if len(self.reference) < 1:
            return False

        if self.opening_indentation_length > self.MaxIndentationLength:
            return False

        if not FootnoteReferenceBlock.is_valid(self.reference, 0, len(self.reference) - 1):
            return False

        return True

    @property
    def type_(self) -> BlockType:
        return BlockType.FootnoteDefinition

    def write(self, context: MarkdownReaderContext) -> None:
        # This block is written along with the FootnoteReferenceBlock.
        pass