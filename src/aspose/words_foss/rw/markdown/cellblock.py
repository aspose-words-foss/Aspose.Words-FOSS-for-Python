from __future__ import annotations
from aspose.words_foss.rw.markdown.inlinecontainerblock import InlineContainerBlock
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
    from aspose.words_foss.model.text.paragraphalignment import ParagraphAlignment
else:
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    MarkdownBlockLevel = _lazy_import(globals(), 'MarkdownBlockLevel', 'aspose.words_foss.rw.markdown.markdownblocklevel', 'MarkdownBlockLevel')
    ParagraphAlignment = _lazy_import(globals(), 'ParagraphAlignment', 'aspose.words_foss.model.text.paragraphalignment', 'ParagraphAlignment')


def _utf16_length(text: str) -> int:
    return len(text.encode("utf-16-le", "surrogatepass")) // 2


class CellBlock(InlineContainerBlock):
    AlignmentChar: str = ':'
    ContentChar: str = '-'
    SeparatorChar: str = '|'

    def __init__(self) -> None:
        super().__init__()
        self.__alignment: ParagraphAlignment = ParagraphAlignment.Center

    @property
    def alignment(self) -> ParagraphAlignment:
        parent_table = self.get_parent(BlockType.Table)
        if parent_table is None or self.index >= parent_table.columns_count:
            return self.__alignment

        return parent_table.delimiter_row[self.index].alignment

    @property
    def allow_closing_without_opening(self) -> bool:
        return True

    @property
    def block_level(self) -> MarkdownBlockLevel:
        return MarkdownBlockLevel.Leaf

    def get_closing(self, txtLine: str, start: int, end: int) -> str:
        i = start
        while i <= end:
            if not 0 <= i < len(txtLine):
                raise IndexError("string index out of range")
            if self.is_opening_char(txtLine[i]):
                break
            i += 1

        if i > end:
            return ""

        if end >= len(txtLine):
            raise IndexError("Index and length must refer to a location within the string.")

        return txtLine[i:end + 1]

    def get_right_indentation(self, txtLine: str, start: int) -> str:
        return ""

    def is_opening_char(self, c: str) -> bool:
        return c == CellBlock.SeparatorChar

    def is_valid_delimiter(self) -> bool:
        has_content = False

        content = self.content_line.strip()
        for i, c in enumerate(content):
            if c == CellBlock.AlignmentChar:
                # The cell alignment character can be only either at the very start or very end.
                if i == 0:
                    self.__alignment = ParagraphAlignment.Left
                elif i == len(content) - 1:
                    self.__alignment = (
                        ParagraphAlignment.Center
                        if self.__alignment == ParagraphAlignment.Left
                        else ParagraphAlignment.Right
                    )
                else:
                    return False
            elif c == CellBlock.ContentChar:
                has_content = True
            else:
                # Any other character is not valid in delimiter cell.
                return False

        return has_content

    @property
    def length(self) -> int:
        # Closing in cell starts at the closing pipe | and lasts to the end of whole line.
        # So, need to limit it to just a closing pipe.
        return (len(self.opening_indentation)
                + len(self.opening)
                + len(self.content_line)
                + min(len(self.closing), 1))

    @property
    def opening_search_limit(self) -> int:
        return 1

    def try_append(self, block: Block) -> bool:
        if block.type_ in (
            BlockType.Inline,
            BlockType.BoldInline,
            BlockType.ItalicInline,
            BlockType.Strikethrough,
            BlockType.Underline,
            BlockType.InlineCode,
        ):
            return super().try_append(block)
        return False

    def try_parse(self, txtLine: str, start: int) -> bool:
        if not self.parse(txtLine, start):
            return False

        # There should be either opening or closing cell separator (|).
        if len(self.opening) == 0 and len(self.closing) == 0:
            return False

        # Check if this is just a single trailing separator.
        # WORDSNET-26368 Trim whitespace characters after single trailing separator.
        if len(self.opening) != 0 and len(self.closing) == 0 and self.content_line.strip() == "":
            return False

        self.content_lines.append(self.content_line)
        return True

    @property
    def type_(self) -> BlockType:
        return BlockType.Cell

    def write(self, context: 'MarkdownReaderContext') -> None:
        parent_table = self.get_parent(BlockType.Table)

        # The spec says, that if there are a number of cells greater than the number of cells
        # in the header row the excess is ignored.
        if self.index >= parent_table.columns_count:
            return

        super().write(context)