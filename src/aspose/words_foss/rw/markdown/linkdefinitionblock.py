from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.rw.markdown.containerblock import ContainerBlock
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.globalization import CompareOptions
    from dotnet.globalization import CultureInfo
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.inlineblock import InlineBlock
    from aspose.words_foss.rw.markdown.linkdestinationblock import LinkDestinationBlock
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
    from aspose.words_foss.rw.markdown import markdownutil
else:
    CompareOptions = _lazy_import(globals(), 'CompareOptions', 'dotnet.globalization', 'CompareOptions')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    InlineBlock = _lazy_import(globals(), 'InlineBlock', 'aspose.words_foss.rw.markdown.inlineblock', 'InlineBlock')
    LinkDestinationBlock = _lazy_import(globals(), 'LinkDestinationBlock', 'aspose.words_foss.rw.markdown.linkdestinationblock', 'LinkDestinationBlock')
    MarkdownBlockLevel = _lazy_import(globals(), 'MarkdownBlockLevel', 'aspose.words_foss.rw.markdown.markdownblocklevel', 'MarkdownBlockLevel')
    markdownutil = _lazy_import(globals(), 'markdownutil', 'aspose.words_foss.rw.markdown', 'markdownutil')

if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.reader.markdownreadercontext import MarkdownReaderContext


class LinkDefinitionBlock(ContainerBlock):
    __opening_delimiter: str = "["
    __closing_delimiter: str = "]:"

    def __init__(self) -> None:
        super().__init__()
        self.__opening_index: int = -1
        self.__closing_index: int = -1
        self.__content_index: int = 0
        self.__link_destination: LinkDestinationBlock = None
        self.__reference: str = None
        self.__destination: str = None

    @property
    def allow_closing_without_opening(self) -> bool:
        return True

    @property
    def block_level(self) -> MarkdownBlockLevel:
        return MarkdownBlockLevel.Block

    @property
    def destination(self) -> str:
        return self.__destination

    @destination.setter
    def destination(self, value: str) -> None:
        self.__destination = value

    def get_closing(self, txtLine: str, start: int, end: int) -> str:
        # The Closing is not allowed without Opening.
        if self.__opening_index < 0:
            return ""

        self.__closing_index = CultureInfo.invariant_culture.compare_info.index_of(
            txtLine, self.__closing_delimiter, self.__content_index, CompareOptions.None_)
        if self.__closing_index <= self.__content_index:
            self.__closing_index = -1

        return "" if self.__closing_index == -1 else self.__closing_delimiter

    def get_opening(self, txtLine: str, start: int) -> str:
        # Check the Opening fits in txtLine.
        if (start + len(self.__opening_delimiter)) > len(txtLine):
            return ""

        opening_index = CultureInfo.invariant_culture.compare_info.index_of(
            txtLine, self.__opening_delimiter, start, len(self.__opening_delimiter), CompareOptions.None_)
        if opening_index != 0:
            return ""

        self.__opening_index = opening_index
        self.__content_index = start + len(self.__opening_delimiter)

        return self.__opening_delimiter

    def get_right_indentation(self, txtLine: str, start: int) -> str:
        return ""

    def is_valid(self) -> bool:
        return (self.__opening_index != -1
                and self.__content_index > self.__opening_index
                and self.__closing_index > self.__content_index
                and len(self.reference) > 0
                and len(self.destination) > 0
                and LinkDestinationBlock.is_valid(self.destination, 0, len(self.destination) - 1))

    @property
    def link_destination(self) -> LinkDestinationBlock:
        if self.__link_destination is None:
            self.__link_destination = LinkDestinationBlock()
            self.__link_destination.add(InlineBlock(self.destination))

        return self.__link_destination

    @staticmethod
    def normalize_string(text: str) -> str:
        while "\r" in text or "\n" in text:
            text = text.replace("\r", " ")
            text = text.replace("\n", " ")

        return LinkDefinitionBlock.trim_in_place(text)

    @property
    def opening_search_limit(self) -> int:
        return len(self.__opening_delimiter)

    @property
    def reference(self) -> str:
        return self.__reference

    @reference.setter
    def reference(self, value: str) -> None:
        self.__reference = value

    def reset(self) -> None:
        self.remove_all_parts()
        self.__opening_index = -1
        self.__closing_index = -1
        self.__content_index = -1
        self.reference = ""
        self.destination = ""

    @staticmethod
    def trim_in_place(text: str) -> str:
        result = text.strip()

        while "  " in result:
            result = result.replace("  ", " ")

        return result

    def try_append(self, block: Block) -> bool:
        # LinkDefinitionBlock can only be appended externally.
        return False

    def try_parse(self, txtLine: str, start: int) -> bool:
        text = LinkDefinitionBlock.trim_in_place(txtLine)

        if not self.parse(text, start):
            return False

        if self.opening != "" and self.closing == "":
            return True

        if self.closing != "":
            self.reference = CultureInfo.invariant_culture.text_info.to_upper(
                LinkDefinitionBlock.normalize_string(text[1:self.__closing_index]))
            if markdownutil.has_non_escaped_characters(self.reference, 0, len(self.reference) - 1, '[', ']'):
                return False

            destination_index = self.__closing_index + len(self.__closing_delimiter)
            self.destination = text[destination_index:].lstrip()

            if (LinkDestinationBlock.is_valid(self.destination.lstrip(), 0, len(self.destination) - 1)
                    or LinkDestinationBlock.is_valid(self.destination.lstrip() + "'", 0, len(self.destination))):
                return True

        return False

    @property
    def type_(self) -> BlockType:
        return BlockType.LinkDefinition

    def write(self, context: 'MarkdownReaderContext') -> None:
        # LinkDefinitionBlock is not written into a model.
        pass