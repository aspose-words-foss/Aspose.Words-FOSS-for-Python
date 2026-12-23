from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.atxheadingblock import AtxHeadingBlock
    from aspose.words_foss.rw.markdown.blanklineblock import BlankLineBlock
    from aspose.words_foss.rw.markdown.bulletlistitemblock import BulletListItemBlock
    from aspose.words_foss.rw.markdown.cellblock import CellBlock
    from aspose.words_foss.rw.markdown.endoflineblock import EndOfLineBlock
    from aspose.words_foss.rw.markdown.fencedcodeblock import FencedCodeBlock
    from aspose.words_foss.rw.markdown.footnotedefinitionblock import FootnoteDefinitionBlock
    from aspose.words_foss.rw.markdown.horizontalruleblock import HorizontalRuleBlock
    from aspose.words_foss.rw.markdown.indentedcodeblock import IndentedCodeBlock
    from aspose.words_foss.rw.markdown.linkdefinitionblock import LinkDefinitionBlock
    from aspose.words_foss.rw.markdown.orderedlistitemblock import OrderedListItemBlock
    from aspose.words_foss.rw.markdown.paragraphblock import ParagraphBlock
    from aspose.words_foss.rw.markdown.quoteblock import QuoteBlock
    from aspose.words_foss.rw.markdown.rowblock import RowBlock
    from aspose.words_foss.rw.markdown.setextheadingblock import SetextHeadingBlock
    from aspose.words_foss.rw.markdown.tableblock import TableBlock
    from dotnet.exceptions import InvalidOperationException
else:
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    AtxHeadingBlock = _lazy_import(globals(), 'AtxHeadingBlock', 'aspose.words_foss.rw.markdown.atxheadingblock', 'AtxHeadingBlock')
    BlankLineBlock = _lazy_import(globals(), 'BlankLineBlock', 'aspose.words_foss.rw.markdown.blanklineblock', 'BlankLineBlock')
    BulletListItemBlock = _lazy_import(globals(), 'BulletListItemBlock', 'aspose.words_foss.rw.markdown.bulletlistitemblock', 'BulletListItemBlock')
    CellBlock = _lazy_import(globals(), 'CellBlock', 'aspose.words_foss.rw.markdown.cellblock', 'CellBlock')
    EndOfLineBlock = _lazy_import(globals(), 'EndOfLineBlock', 'aspose.words_foss.rw.markdown.endoflineblock', 'EndOfLineBlock')
    FencedCodeBlock = _lazy_import(globals(), 'FencedCodeBlock', 'aspose.words_foss.rw.markdown.fencedcodeblock', 'FencedCodeBlock')
    FootnoteDefinitionBlock = _lazy_import(globals(), 'FootnoteDefinitionBlock', 'aspose.words_foss.rw.markdown.footnotedefinitionblock', 'FootnoteDefinitionBlock')
    HorizontalRuleBlock = _lazy_import(globals(), 'HorizontalRuleBlock', 'aspose.words_foss.rw.markdown.horizontalruleblock', 'HorizontalRuleBlock')
    IndentedCodeBlock = _lazy_import(globals(), 'IndentedCodeBlock', 'aspose.words_foss.rw.markdown.indentedcodeblock', 'IndentedCodeBlock')
    LinkDefinitionBlock = _lazy_import(globals(), 'LinkDefinitionBlock', 'aspose.words_foss.rw.markdown.linkdefinitionblock', 'LinkDefinitionBlock')
    OrderedListItemBlock = _lazy_import(globals(), 'OrderedListItemBlock', 'aspose.words_foss.rw.markdown.orderedlistitemblock', 'OrderedListItemBlock')
    ParagraphBlock = _lazy_import(globals(), 'ParagraphBlock', 'aspose.words_foss.rw.markdown.paragraphblock', 'ParagraphBlock')
    QuoteBlock = _lazy_import(globals(), 'QuoteBlock', 'aspose.words_foss.rw.markdown.quoteblock', 'QuoteBlock')
    RowBlock = _lazy_import(globals(), 'RowBlock', 'aspose.words_foss.rw.markdown.rowblock', 'RowBlock')
    SetextHeadingBlock = _lazy_import(globals(), 'SetextHeadingBlock', 'aspose.words_foss.rw.markdown.setextheadingblock', 'SetextHeadingBlock')
    TableBlock = _lazy_import(globals(), 'TableBlock', 'aspose.words_foss.rw.markdown.tableblock', 'TableBlock')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


def create(type: BlockType) -> Block:
    if type == BlockType.Paragraph:
        return ParagraphBlock()
    if type == BlockType.EndOfLine:
        return EndOfLineBlock()
    if type == BlockType.AtxHeading:
        return AtxHeadingBlock()
    if type == BlockType.SetextHeading:
        return SetextHeadingBlock()
    if type == BlockType.BlankLine:
        return BlankLineBlock()
    if type == BlockType.Quote:
        return QuoteBlock()
    if type == BlockType.Table:
        return TableBlock()
    if type == BlockType.Row:
        return RowBlock()
    if type == BlockType.Cell:
        return CellBlock()
    if type == BlockType.HorizontalRule:
        return HorizontalRuleBlock()
    if type == BlockType.IndentedCode:
        return IndentedCodeBlock()
    if type == BlockType.FencedCode:
        return FencedCodeBlock()
    if type == BlockType.FootnoteDefinition:
        return FootnoteDefinitionBlock()
    if type == BlockType.BulletListItem:
        return BulletListItemBlock()
    if type == BlockType.OrderedListItem:
        return OrderedListItemBlock()
    if type == BlockType.LinkDefinition:
        return LinkDefinitionBlock()
    raise InvalidOperationException("Invalid block type: " + type.name)