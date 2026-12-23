from __future__ import annotations
from aspose.words_foss.rw.markdown.containerblock import ContainerBlock
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.inlineblock import InlineBlock
    from aspose.words_foss.rw.markdown.inlinecodedelimiter import InlineCodeDelimiter
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
    from aspose.words_foss.rw.markdown.reader.markdownreadercontext import MarkdownReaderContext
    from aspose.words_foss.rw.markdown.markdownutil import normalize
else:
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    InlineBlock = _lazy_import(globals(), 'InlineBlock', 'aspose.words_foss.rw.markdown.inlineblock', 'InlineBlock')
    InlineCodeDelimiter = _lazy_import(globals(), 'InlineCodeDelimiter', 'aspose.words_foss.rw.markdown.inlinecodedelimiter', 'InlineCodeDelimiter')
    MarkdownBlockLevel = _lazy_import(globals(), 'MarkdownBlockLevel', 'aspose.words_foss.rw.markdown.markdownblocklevel', 'MarkdownBlockLevel')
    normalize = _lazy_import(globals(), 'normalize', 'aspose.words_foss.rw.markdown.markdownutil', 'normalize')


class InlineCodeBlock(ContainerBlock):
    def __init__(self, delimiterLength: int) -> None:
        super().__init__()
        self.__delimiter: str = InlineCodeDelimiter.Character * delimiterLength

    @property
    def block_level(self) -> MarkdownBlockLevel:
        return MarkdownBlockLevel.Inline

    @property
    def delimiter_length(self) -> int:
        return len(self.__delimiter)

    @property
    def text(self) -> str:
        return self.__delimiter + super().text + self.__delimiter

    def try_append(self, block: Block) -> bool:

        normalized_text = normalize(block.text)
        self.add(InlineBlock(normalized_text))

        return True

    def try_parse(self, txtLine: str, start: int) -> bool:
        return False

    @property
    def type_(self) -> BlockType:
        return BlockType.InlineCode

    def write(self, context: MarkdownReaderContext) -> None:
        context.open(self)
        context.builder.write(super().text)
        context.close(self)