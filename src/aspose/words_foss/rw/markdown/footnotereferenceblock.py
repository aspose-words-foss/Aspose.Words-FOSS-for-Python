from __future__ import annotations
import unicodedata
from typing import overload

from aspose.words_foss.rw.markdown.containerblock import ContainerBlock
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.delimiter import Delimiter
    from aspose.words_foss.rw.markdown.footnoteopeningdelimiter import FootnoteOpeningDelimiter
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
    from aspose.words_foss.rw.markdown.reader.markdownreadercontext import MarkdownReaderContext
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    MarkdownBlockLevel = _lazy_import(globals(), 'MarkdownBlockLevel', 'aspose.words_foss.rw.markdown.markdownblocklevel', 'MarkdownBlockLevel')


class FootnoteReferenceBlock(ContainerBlock):
    __unallowable_special_chars: list[str] = ['~', '`', '!', ':', '&', '*', '_', '<', '\\', '[', ']', '{', '}']
    OpeningDelimiter: str = "[^"
    ClosingDelimiter: str = "]"

    def __init__(self) -> None:
        super().__init__()
        self.__definition_block = None

    @property
    def block_level(self) -> MarkdownBlockLevel:
        return MarkdownBlockLevel.Inline

    @property
    def definition_block(self) -> 'FootnoteDefinitionBlock':
        return self.__definition_block

    @definition_block.setter
    def definition_block(self, value: 'FootnoteDefinitionBlock') -> None:
        self.__definition_block = value

    @overload
    @staticmethod
    def is_valid(opening: FootnoteOpeningDelimiter, closing: Delimiter, /) -> bool: ...

    @overload
    @staticmethod
    def is_valid(text: str, startIndex: int, endIndex: int, /) -> bool: ...

    @staticmethod
    def is_valid(opening: FootnoteOpeningDelimiter | str, closing: Delimiter | int, endIndex: int = ..., /) -> bool:
        if isinstance(opening, str):
            text = opening
            start_index = closing
            end_index = endIndex
            min_reference_length = 1
            if (end_index - start_index + 1) < min_reference_length:
                return False
            for i in range(start_index, end_index + 1):
                ch = text[i]
                if (ch in '\t\n\x0b\x0c\r\x85'
                        or unicodedata.category(ch) in ('Zs', 'Zl', 'Zp')
                        or arrayutil.find_char_in_array(FootnoteReferenceBlock.__unallowable_special_chars, ch)):
                    return False
            return True

        return (opening.link_text_opening is not None
                and FootnoteReferenceBlock.is_valid(opening.text, opening.end + 1, closing.start - 1))

    @property
    def reference(self) -> str:
        return super().text

    def resolve(self, footnoteDefinitionBlocks: 'HashSetGeneric[FootnoteDefinitionBlock]') -> None:
        # The different markdown editors process definitions with duplicated references in different ways.
        # As we are attracting preferably to GitLab, we take the first Definition we encounter.
        for definition_block in footnoteDefinitionBlocks:
            if self.set_definition(definition_block):
                break

    def set_definition(self, definitionBlock: 'FootnoteDefinitionBlock') -> bool:
        if definitionBlock.reference != self.reference:
            return False
        self.definition_block = definitionBlock
        return True

    @property
    def text(self) -> str:
        return self.OpeningDelimiter + self.reference + self.ClosingDelimiter

    def try_append(self, block: Block) -> bool:
        self.add(block)
        return True

    def try_parse(self, txtLine: str, start: int) -> bool:
        return False

    @property
    def type_(self) -> BlockType:
        return BlockType.FootnoteReference

    def write(self, context: MarkdownReaderContext) -> None:
        # If there is no an appropriate FootnoteDefinition, then write it as just a simple inline text.
        definition_block = self.definition_block
        if definition_block is None or context._MarkdownReaderContext__footnote is not None:
            context.builder.write(self.text)
        else:
            context.open(self)
            for definition_block_child in definition_block:
                definition_block_child.write(context)
            context.close(self)
