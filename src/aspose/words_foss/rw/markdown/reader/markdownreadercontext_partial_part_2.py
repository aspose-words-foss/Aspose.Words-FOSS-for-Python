from __future__ import annotations
from aspose.words_foss.model.borders.border import Border
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.stringtointdictionary import StringToIntDictionary
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.borders.linestyle import LineStyle
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
    from aspose.words_foss.rw.markdown import markdownutil
    from aspose.words_foss.rw.markdown.orderedlistitemblock import OrderedListItemBlock
    from aspose.words_foss.model.styles.style import Style
else:
    StringToIntDictionary = _lazy_import(globals(), 'StringToIntDictionary', 'aspose.foundation.collections.auto.stringtointdictionary', 'StringToIntDictionary')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    LineStyle = _lazy_import(globals(), 'LineStyle', 'aspose.words_foss.model.borders.linestyle', 'LineStyle')
    markdownutil = _lazy_import(globals(), 'markdownutil', 'aspose.words_foss.rw.markdown', 'markdownutil')


class MarkdownReaderContext_partial_part_2:

    def decorate(self, style: Style, block: Block) -> None:
        from aspose.words_foss.rw.markdown.reader.markdownreadercontext import MarkdownReaderContext

        block_type = block.type_
        if block_type == BlockType.BulletListItem:
            self.decorate_bullet_list(style, block)
        elif block_type == BlockType.OrderedListItem:
            self.decorate_ordered_list(style, block)
        elif block_type == BlockType.Quote:
            self.decorate_quote(style)
        elif block_type in (BlockType.IndentedCode, BlockType.FencedCode):
            MarkdownReaderContext.decorate_code(style)
        elif block_type == BlockType.InlineCode:
            MarkdownReaderContext.decorate_inline_code(style)

    def decorate_ordered_list(self, style: Style, block: OrderedListItemBlock) -> None:
        self.apply_list(style.para_pr, block)

    @staticmethod
    def decorate_quote(style: Style) -> None:
        style.para_pr.border_left = Border(LineStyle.Single, 18, DrColor.from_argb(0x9F, 0x9F, 0x9F))

    @staticmethod
    def get_inline_code_style_name(block: "InlineCodeBlock") -> str:
        delimiter_length = f".{block.delimiter_length}" if block.delimiter_length > 1 else ""
        return f"{markdownutil.InlineCodeStyleName}{delimiter_length}"

    def get_style_name(self, block: Block) -> str:
        block_type = block.type_
        if block_type in (
            BlockType.Quote,
            BlockType.BulletListItem,
            BlockType.OrderedListItem,
            BlockType.FootnoteDefinition,
        ):
            style_name = self.get_unique_style_name(block)
        elif block_type == BlockType.AtxHeading:
            style_name = f"{markdownutil.HeadingStyleName} {block.level}"
        elif block_type == BlockType.HtmlTag:
            level = block.heading_tag_level
            style_name = "Normal" if level == -1 else f"{markdownutil.HeadingStyleName} {level}"
        elif block_type == BlockType.SetextHeading:
            style_name = f"{markdownutil.SetextHeadingStyleName}{block.level}"
        elif block_type == BlockType.IndentedCode:
            style_name = markdownutil.IndentedCodeStyleName
        elif block_type == BlockType.FencedCode:
            info_string = block.info
            separator = "." if len(info_string) > 0 else ""
            style_name = f"{markdownutil.FencedCodeStyleName}{separator}{info_string}"
        else:
            style_name = "Normal"
        return style_name

    def get_unique_style_name(self, block: Block) -> str:

        block_type = block.type_
        if block_type == BlockType.Quote:
            base_style_name = markdownutil.QuoteStyleName
        elif block_type in (BlockType.BulletListItem, BlockType.OrderedListItem):
            base_style_name = markdownutil.ListStyleName
        elif block_type == BlockType.FootnoteDefinition:
            base_style_name = markdownutil.FootnoteStyleName
        else:
            raise ArgumentOutOfRangeException(f"Unexpected block type: {block_type.name}")

        used_count = self._MarkdownReaderContext__used_block_styles[base_style_name]
        if StringToIntDictionary.is_null_substitute(used_count):
            unique_style_name = base_style_name
            used_count = 1
        else:
            unique_style_name = f"{base_style_name}{used_count}"
            used_count += 1

        self._MarkdownReaderContext__used_block_styles[base_style_name] = used_count
        return unique_style_name