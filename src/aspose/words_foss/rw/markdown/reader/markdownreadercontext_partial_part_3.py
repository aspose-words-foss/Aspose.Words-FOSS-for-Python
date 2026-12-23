from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.words_foss.model.text.underline import Underline
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.rw.markdown.atxheadingblock import AtxHeadingBlock
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.markdownblocklevel import MarkdownBlockLevel
else:
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    AtxHeadingBlock = _lazy_import(globals(), 'AtxHeadingBlock', 'aspose.words_foss.rw.markdown.atxheadingblock', 'AtxHeadingBlock')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    MarkdownBlockLevel = _lazy_import(globals(), 'MarkdownBlockLevel', 'aspose.words_foss.rw.markdown.markdownblocklevel', 'MarkdownBlockLevel')

if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.htmltagblock import HtmlTagBlock
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.styles.style import Style


class MarkdownReaderContext_partial_part_3:
    def apply_formatting(self, paraPr: 'ParaPr', block: 'Block') -> None:
        style = self.get_style(block)

        paraPr[paraattr.Istd] = style.istd

        # IN. There is slightly complicated behavior for HorizontalRules in specification editor at
        # https://spec.commonmark.org/dingus/ (see TestBulletListK and TestBulletListF). It applies an
        # empty bullet to a first horizontal rule in a list and moves down real non-empty bullet to a
        # first non-horizontal rule paragraph inside the same list. However, it is not obvious behavior
        # that is not somehow explained in the specification. As it very complicates code and seems is not
        # very frequent case, lets postpone this for a while.
        self.apply_list(paraPr, block)

    def clear_formatting(self) -> None:
        self._MarkdownReaderContext__builder.clear_font()
        self._MarkdownReaderContext__builder.current_paragraph.para_pr.clear()

        self._MarkdownReaderContext__bold_count = 0
        self._MarkdownReaderContext__italic_count = 0
        self._MarkdownReaderContext__strikethrough_count = 0
        self._MarkdownReaderContext__underline_count = 0

    def close_html_inline(self, block: 'HtmlTagBlock') -> bool:
        tag_name = block.tag_name
        if tag_name in ("p", "h1", "h2", "h3", "h4", "h5", "h6"):
            if not block.is_last_child:
                self.start_new_para()
        elif tag_name == "i":
            self._MarkdownReaderContext__italic_count -= 1
            self._MarkdownReaderContext__builder.italic = (
                self._MarkdownReaderContext__italic_count > 0
            )
        elif tag_name in ("b", "strong"):
            self._MarkdownReaderContext__bold_count -= 1
            self._MarkdownReaderContext__builder.bold = (
                self._MarkdownReaderContext__bold_count > 0
            )
        elif tag_name == "sup":
            self._MarkdownReaderContext__superscript_count -= 1
            self._MarkdownReaderContext__builder.font.superscript = (
                self._MarkdownReaderContext__superscript_count > 0
            )
        elif tag_name == "sub":
            self._MarkdownReaderContext__subscript_count -= 1
            self._MarkdownReaderContext__builder.font.subscript = (
                self._MarkdownReaderContext__subscript_count > 0
            )
        elif tag_name == "u":
            self._MarkdownReaderContext__underline_count -= 1
            if self._MarkdownReaderContext__underline_count == 0:
                self._MarkdownReaderContext__builder.font.underline = Underline.None_
        elif tag_name in ("strike", "del", "s"):
            self._MarkdownReaderContext__strikethrough_count -= 1
            self._MarkdownReaderContext__builder.font.strike_through = (
                self._MarkdownReaderContext__strikethrough_count > 0
            )
        elif tag_name == "br":
            self.apply_formatting(
                self._MarkdownReaderContext__builder.current_paragraph.para_pr,
                block,
            )
            self.start_new_para()
        elif tag_name == "code":
            self._MarkdownReaderContext__builder.font.style = (
                self._MarkdownReaderContext__builder.document.styles.get_by_sti(
                    StyleIdentifier.DefaultParagraphFont, True
                )
            )
        else:
            return False

        return True

    def create_style(self, block: 'Block', baseStyle: 'Style', hashCode: int) -> 'Style':
        style_name = self.get_style_name(block)
        style = self.fetch_style(style_name, StyleType.Paragraph)
        if style.style_identifier != StyleIdentifier.Normal and baseStyle is not None:
            style.based_on_istd = baseStyle.istd

        self.decorate(style, block)
        self._MarkdownReaderContext__blocks_chain_hashcode_to_style.add(hashCode, style)

        return style

    def get_style(self, block: 'Block') -> 'Style':
        from aspose.words_foss.rw.markdown.reader.markdownreadercontext import MarkdownReaderContext

        style = None

        prev_block = None
        cur_block = block

        # This a hashcode for the current chain of blocks.
        cur_hash_code = 0

        can_skip_block = False

        while cur_block is not None and cur_block.type_ != BlockType.Document:
            base_style = style

            cur_hash_code = MarkdownReaderContext.get_hash_code(cur_block, cur_hash_code)

            style = self._MarkdownReaderContext__blocks_chain_hashcode_to_style[cur_hash_code]
            if style is None:
                cur_type = cur_block.type_
                if cur_type == BlockType.Paragraph:
                    if self.is_para_or_heading(prev_block):
                        can_skip_block = True
                elif cur_type == BlockType.HtmlTag:
                    if self.is_para_or_heading(prev_block) and block.is_para_or_heading:
                        can_skip_block = True
                elif cur_type == BlockType.SetextHeading:
                    # For setext heading we want a corresponding Heading style to be the base style.
                    atx_heading_block = AtxHeadingBlock()
                    atx_heading_block.level = cur_block.level
                    base_style = self.get_style(atx_heading_block)
                elif cur_type in (BlockType.OrderedListItem, BlockType.BulletListItem):
                    if prev_block is not None:
                        # We can omit list style for this block if this is a terminal list (contains only a Leaf block)
                        # or its child non-leaf block is not first in this list.
                        if prev_block.block_level == MarkdownBlockLevel.Leaf or not prev_block.is_first_child:
                            can_skip_block = True

                if can_skip_block:
                    style = base_style
                    can_skip_block = False
                else:
                    style = self.get_existing_style(cur_block, base_style)

                    # If style is not found in an existing collection, then create a new one.
                    if style is None:
                        style = self.create_style(cur_block, base_style, cur_hash_code)

            prev_block = cur_block
            cur_block = cur_block.parent

        return style

    @staticmethod
    def is_para_or_heading(block: 'Block') -> bool:
        if block is None:
            return False

        if block.type_ == BlockType.Paragraph:
            return True

        if block.type_ == BlockType.HtmlTag and block.is_para_or_heading:
            return True

        return False

    def start_new_para(self) -> None:
        # To close paragraph insert paragraph break.
        if self._MarkdownReaderContext__footnote is None:
            self._MarkdownReaderContext__builder.writeln()