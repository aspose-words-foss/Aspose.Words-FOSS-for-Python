from __future__ import annotations
from typing import TYPE_CHECKING, overload

from aspose.words_foss.rw.markdown.inlinecontainerblock import InlineContainerBlock
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.block import Block
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.rw.markdown.inlineblock import InlineBlock
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
else:
    Block = _lazy_import(globals(), 'Block', 'aspose.words_foss.rw.markdown.block', 'Block')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    InlineBlock = _lazy_import(globals(), 'InlineBlock', 'aspose.words_foss.rw.markdown.inlineblock', 'InlineBlock')
    MarkdownBlockLevel = _lazy_import(globals(), 'MarkdownBlockLevel', 'aspose.words_foss.rw.markdown.markdownblocklevel', 'MarkdownBlockLevel')

if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.reader.markdownreadercontext import MarkdownReaderContext


class CodeBlockBase(InlineContainerBlock):
    @property
    def block_level(self) -> MarkdownBlockLevel:
        return MarkdownBlockLevel.Leaf

    def get_inline_text(self) -> str:
        sb = StringBuilder()
        for i in range(len(self.content_lines)):
            sb.append(self.content_lines[i])

            # Append EOL to each line except of very last one.
            if i < len(self.content_lines) - 1:
                sb.append(self.LineSeparator)

        return sb.to_string()

    @overload
    def parse(self) -> None: ...
    @overload
    def parse(self, txtLine: str, start: int, /) -> bool: ...
    def parse(self, txtLine: str = ..., start: int = ..., /) -> None | bool:
        if txtLine is ...:
            inline_text = self.get_inline_text()
            inline_block = InlineBlock(inline_text)
            if not self.try_append(inline_block):
                self.add(inline_block)

            # No need to keep text lines in a memory after they were parsed as inlines.
            self.content_lines.clear()
            self.remove_all_parts()
            return None
        return Block.parse(self, txtLine, start)

    def write(self, context: 'MarkdownReaderContext') -> None:
        context.open(self)
        context.builder.write(self.text)
        context.close(self)