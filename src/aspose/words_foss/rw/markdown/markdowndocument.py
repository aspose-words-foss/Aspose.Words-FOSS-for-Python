from __future__ import annotations
from typing import TYPE_CHECKING, overload

from aspose.words_foss.rw.markdown.containerblock import ContainerBlock
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blockaction import BlockAction
    from aspose.words_foss.rw.markdown.reader.blockparser import BlockParser
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from dotnet.encoding import StreamReader
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.markdown.linkdefinitionblock import LinkDefinitionBlock
    from aspose.words_foss.model.progress.loadingprogressprocessor import LoadingProgressProcessor
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
    from aspose.words_foss.model.loading.markdownloadoptions import MarkdownLoadOptions
    from aspose.words_foss.rw.markdown.markdownutil import get_chars_count
else:
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    BlockAction = _lazy_import(globals(), 'BlockAction', 'aspose.words_foss.rw.markdown.blockaction', 'BlockAction')
    BlockParser = _lazy_import(globals(), 'BlockParser', 'aspose.words_foss.rw.markdown.reader.blockparser', 'BlockParser')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    LinkDefinitionBlock = _lazy_import(globals(), 'LinkDefinitionBlock', 'aspose.words_foss.rw.markdown.linkdefinitionblock', 'LinkDefinitionBlock')
    MarkdownBlockLevel = _lazy_import(globals(), 'MarkdownBlockLevel', 'aspose.words_foss.rw.markdown.markdownblocklevel', 'MarkdownBlockLevel')
    get_chars_count = _lazy_import(globals(), 'get_chars_count', 'aspose.words_foss.rw.markdown.markdownutil', 'get_chars_count')

if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.footnotedefinitionblock import FootnoteDefinitionBlock
    from aspose.words_foss.rw.markdown.listitemblock import ListItemBlock


class MarkdownDocument(ContainerBlock):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, loadOptions: MarkdownLoadOptions, /) -> None: ...
    def __init__(self, loadOptions: MarkdownLoadOptions = ..., /) -> None:
        super().__init__()
        self.__block_parser = BlockParser()
        self.__cur_parsed_block = None
        self.__footnote_definitions = HashSetGeneric()
        self.__link_definitions = {}
        self.__load_options = None if loadOptions is ... else loadOptions

    def add_block(self, block: Block) -> None:
        # It is not necessary to keep blank blocks in a markdown tree.
        if block.type_ != BlockType.BlankLine and block.type_ != BlockType.EndOfLine:
            self.add(block)

    @property
    def block_level(self) -> MarkdownBlockLevel:
        return MarkdownBlockLevel.Block

    @property
    def footnote_definitions(self) -> "HashSetGeneric[FootnoteDefinitionBlock]":
        return self.__footnote_definitions

    @property
    def link_definitions(self) -> dict[str, LinkDefinitionBlock]:
        return self.__link_definitions

    @property
    def load_options(self) -> MarkdownLoadOptions:
        return self.__load_options

    @staticmethod
    def parse_inlines(block: Block) -> None:
        from aspose.words_foss.rw.markdown.inlinecontainerblock import InlineContainerBlock

        if isinstance(block, InlineContainerBlock):
            block.parse()
        elif isinstance(block, ContainerBlock):
            for child_block in block:
                MarkdownDocument.parse_inlines(child_block)

    def parse_link_definitions(self) -> None:
        empty_paras = []
        for child_block in self:
            if child_block.type_ == BlockType.Paragraph or child_block.type_ == BlockType.SetextHeading:
                paragraph_block = child_block
                # WORDSNET-26064 Blank lines kept on purpose are not link definitions.
                if paragraph_block.is_empty and len(paragraph_block.content_lines) == 0:
                    continue

                link_definition_content = StringBuilder()
                link_definition_block = LinkDefinitionBlock()

                content_lines = paragraph_block.content_lines
                start_content_index = 0
                end_content_index = 0
                while end_content_index < len(content_lines):
                    link_def_candidate = (
                        link_definition_content.to_string() + " " + content_lines[end_content_index]
                    )
                    if not link_definition_block.try_parse(link_def_candidate, 0):
                        link_definition_block.reset()
                        link_definition_block.try_parse(link_definition_content.to_string(), 0)
                        link_definition_content.length = 0
                        if link_definition_block.is_valid():
                            end_content_index = 0
                            if link_definition_block.reference not in self.__link_definitions:
                                self.__link_definitions[link_definition_block.reference] = link_definition_block
                            remove_count = end_content_index - start_content_index + 1
                            if remove_count < 0:
                                raise ArgumentOutOfRangeException("count", "Non-negative number required.")
                            del content_lines[start_content_index:start_content_index + remove_count]
                            link_definition_block = LinkDefinitionBlock()
                        else:
                            end_content_index += 1

                        start_content_index = end_content_index
                    else:
                        link_definition_content.append_line(content_lines[end_content_index])
                        end_content_index += 1

                if link_definition_block.is_valid():
                    end_content_index -= 1
                    if link_definition_block.reference not in self.__link_definitions:
                        self.__link_definitions[link_definition_block.reference] = link_definition_block
                    remove_count = end_content_index - start_content_index + 1
                    if remove_count < 0:
                        raise ArgumentOutOfRangeException("count", "Non-negative number required.")
                    del content_lines[start_content_index:start_content_index + remove_count]

                if paragraph_block.count == 0 and len(paragraph_block.content_lines) == 0:
                    empty_paras.append(paragraph_block)

        for paragraph_block in empty_paras:
            paragraph_block.remove()

    def read(self, reader: StreamReader, progressProcessor: LoadingProgressProcessor) -> None:
        txt_line = reader.read_line()

        # Note, a markdown block can occupy NOT whole line of a text,
        # so this is a start position of the block inside a current line.
        start = 0
        while txt_line is not None:
            # WORDSNET-22892 Progress notification while loading the document.
            if progressProcessor is not None:
                progressProcessor.execute(reader.base_stream)

            self.__cur_parsed_block = self.__block_parser.parse(txt_line, start)

            # Any line of a text MUST be parsed successfully.
            if self.__cur_parsed_block is None:
                raise InvalidOperationException("Cannot parse a line of text.")

            # Check if the current block falls under some parent list item block, then reparse it.
            # Table blocks are not reparsed as list items.
            list_item_block = None
            if self.__cur_parsed_block.type_ != BlockType.Table:
                list_item_block = self.try_reparse_as_list_item(txt_line, start)

            is_appended = self.try_append(self.__cur_parsed_block)

            # WORDSNET-26064 Preserve empty lines load option.
            if (self.__load_options is not None and self.__load_options.preserve_empty_lines
                    and self.__cur_parsed_block.type_ == BlockType.BlankLine):
                # IndentedCode allows blank lines by design, so do not add extra ones.
                if self.last is None or self.last.type_ != BlockType.IndentedCode:
                    from aspose.words_foss.rw.markdown.paragraphblock import ParagraphBlock

                    self.add(ParagraphBlock()).close()

            # The block type must be excluded from the parser to be parsed as another type.
            if self.__cur_parsed_block.action == BlockAction.Exclude:
                self.__block_parser.exclude(self.__cur_parsed_block.type_)
                continue

            if not is_appended:
                self.add_block(self.__cur_parsed_block)

            if list_item_block is not None:
                list_item_block.action = BlockAction.None_

            # Some types might have been excluded, so initialize all types again.
            self.__block_parser.init_types()

            # Advance start position to a next block.
            start += self.__cur_parsed_block.length
            # Note, C# Length counts UTF-16 code units.

            # Cache footnote definitions to resolve them later.
            if self.__cur_parsed_block.type_ == BlockType.FootnoteDefinition:
                self.__footnote_definitions.add(self.__cur_parsed_block)

            # If there is no remaining text in the current line, then read a new one.
            if (self.__cur_parsed_block.type_ == BlockType.EndOfLine
                    or self.__cur_parsed_block.type_ == BlockType.BlankLine):
                txt_line = reader.read_line()
                start = 0

        self.parse_link_definitions()

        # Remove unnecessary last EOL from a tree, if any.
        last_block = self.get_deepest_opened_child_block(BlockType.Document)
        if last_block is not None and last_block.type_ == BlockType.EndOfLine:
            last_block.remove()

        # After all block structures are read, parse InlineContainer blocks.
        MarkdownDocument.parse_inlines(self)

    def try_parse(self, txtLine: str, start: int) -> bool:
        return False

    def try_reparse_as_list_item(self, txtLine: str, start: int) -> "ListItemBlock":
        list_item_block = self.get_deepest_opened_child_block(
            BlockType.BulletListItem, BlockType.OrderedListItem)

        while list_item_block is not None and list_item_block.action != BlockAction.ReparseListItem:
            # In order to fall under the list item inside a Quote, the block must be in Quote too.
            if ((not list_item_block.is_in_quote or list_item_block.get_parent(BlockType.Quote, False) is not None)
                    and self.__cur_parsed_block.indentation >= list_item_block.list_label_length):
                # The block indentation must be greater or equal to the list label length.
                # Get number of characters to skip in original text for a new block.
                skip_count = get_chars_count(txtLine, start, list_item_block.list_label_length)
                # Reparse as block inside the list item.
                self.__cur_parsed_block = self.__block_parser.parse(txtLine, start + skip_count)
                if self.__cur_parsed_block is None:
                    raise InvalidOperationException("Cannot parse a line of text inside a list item.")

                # Adjust an opening indentation sequence.
                indentation = self.__cur_parsed_block.opening_indentation
                self.__cur_parsed_block.opening_indentation = (
                    txtLine[start:start + skip_count] + ("" if indentation is None else indentation)
                )

                list_item_block.action = BlockAction.ReparseListItem
                break

            list_item_block = list_item_block.get_previous_deep_traversed(
                True, BlockType.BulletListItem, BlockType.OrderedListItem)

        return list_item_block

    @property
    def type_(self) -> BlockType:
        return BlockType.Document