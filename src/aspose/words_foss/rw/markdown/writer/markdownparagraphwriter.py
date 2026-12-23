from __future__ import annotations

import unicodedata
from typing import TYPE_CHECKING, overload

from aspose.foundation.base import debug
from aspose.words_foss.model.text.controlchar import BackslashChar, LineBreak, LineBreakChar, PageBreak, PageBreakChar
from aspose.words_foss.rw.markdown.writer.markdownparagraphwriter_partial_part_1 import MarkdownParagraphWriter_partial_part_1
from aspose.words_foss.rw.markdown.writer.markdownparagraphwriter_partial_part_2 import MarkdownParagraphWriter_partial_part_2
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.foundation.fonts import fontutil
    from aspose.words_foss.rw.markdown.reader.blockparser import BlockParser
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.inlinecodedelimiter import InlineCodeDelimiter
    from aspose.words_foss.rw.markdown.writer.markdownemphaseswriter import MarkdownEmphasesWriter
    from aspose.words_foss.model.saving.markdownlistexportmode import MarkdownListExportMode
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.rw.txt.writer.txtcontentlines import TxtContentLines
    from aspose.words_foss.rw.markdown import markdownutil
    from aspose.words_foss.model.formatting import paraattr
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    fontutil = _lazy_import(globals(), 'fontutil', 'aspose.foundation.fonts', 'fontutil')
    BlockParser = _lazy_import(globals(), 'BlockParser', 'aspose.words_foss.rw.markdown.reader.blockparser', 'BlockParser')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    InlineCodeDelimiter = _lazy_import(globals(), 'InlineCodeDelimiter', 'aspose.words_foss.rw.markdown.inlinecodedelimiter', 'InlineCodeDelimiter')
    MarkdownEmphasesWriter = _lazy_import(globals(), 'MarkdownEmphasesWriter', 'aspose.words_foss.rw.markdown.writer.markdownemphaseswriter', 'MarkdownEmphasesWriter')
    MarkdownListExportMode = _lazy_import(globals(), 'MarkdownListExportMode', 'aspose.words_foss.model.saving.markdownlistexportmode', 'MarkdownListExportMode')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    TxtContentLines = _lazy_import(globals(), 'TxtContentLines', 'aspose.words_foss.rw.txt.writer.txtcontentlines', 'TxtContentLines')
    markdownutil = _lazy_import(globals(), 'markdownutil', 'aspose.words_foss.rw.markdown', 'markdownutil')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.footnotes.footnote import Footnote
    from aspose.words_foss.rw.markdown.writer.markdownwriter import MarkdownWriter
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.paragraph import Paragraph
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.styles.style import Style


class MarkdownParagraphWriter(MarkdownParagraphWriter_partial_part_1, MarkdownParagraphWriter_partial_part_2):
    __html_line_break: str = "<br>"
    __html_heading_open: str = "<h{0}>"
    __html_heading_close: str = "</h{0}>"
    __html_indent: str = "&emsp;"
    __fenced_code_delimiter: str = "~~~"
    __max_left_indent_deviation_percent: float = 10.0

    def __init__(self, paragraph: Paragraph, writer: MarkdownWriter) -> None:
        self.__content_lines = TxtContentLines()
        self.__first_list_style_label_position = -1
        self.__quote_level = -1
        self.__list_level = -1
        self.__styles_markers = StringBuilder()
        self.__direct_list_label = None
        self.__atx_heading = None
        self.__fenced_code = None
        self.__fenced_code_info_string = None
        self.__is_indented_code = False
        self.__is_setext_heading = False
        self.__direct_list_label_position = 0
        self.__parent_footnote = None
        self.__start_at = 0
        self.__list_styles_labels = None
        self.__list_labels = None
        self.__block_parser = None
        self.__paragraph = paragraph
        self.__writer = writer
        self.__prev_paragraph_writer = writer.prev_paragraph_writer
        self.__emphases_writer = MarkdownEmphasesWriter(self.__content_lines, self.__writer, self.document.warning_callback)

        self.init()

        if self.is_need_paragraph_break:
            self.append_text(LineBreak)

    def __str__(self) -> str:
        return self.to_string()

    def append_text(self, text: str, isNeedEscaping: bool = True) -> None:
        if not stringutil.has_chars(text):
            return

        # If text starts from the same character as InlineCode delimiter and InlineCode emphasis is
        # in 'Opening' state, then we need to escape this character with space to avoid it to be
        # a continuation of the opening sequence of the InlineCode delimiter.
        if (text[0] == InlineCodeDelimiter.Character) and self.__emphases_writer.is_inline_code_opening:
            self.current_line.append(' ')

        for c in text:
            if c == LineBreakChar:
                self.__content_lines.new_line()
            elif c == PageBreakChar:
                if self.__writer.save_options.force_page_breaks:
                    self.current_line.append(PageBreak)
            elif c == '.':
                # See TestListEscaping for more details.
                # WORDSNET-25298 Consider 'isNeedEscaping' option.
                if (isNeedEscaping
                        and (self.get_block_type(self.current_line.to_string() + ".") == BlockType.OrderedListItem)
                        and (not self.__paragraph.is_list_item)):
                    self.current_line.append(BackslashChar)

                self.__emphases_writer.flush_pending_opening_emphases()
                self.current_line.append('.')
            else:
                is_white_space = (c in "\t\n\v\f\r\x85") or (unicodedata.category(c) in ("Zs", "Zl", "Zp"))
                if not is_white_space:
                    # Check if the current line starts with whitespace characters,
                    # then wrap it into InlineCode to preserve in exported Markdown paragraph.
                    if (self.current_line.length > 0) and stringutil.contains_only_whitespaces(self.current_line):
                        # Let's consider single whitespace in footnote description as a separator between
                        # its reference and its text and do not wrap it into InlineCode markers.
                        if (not self.is_in_footnote) or self.current_line.length > 1:
                            self.wrap_into_inline_code()

                    self.__emphases_writer.flush_pending_opening_emphases()

                    if isNeedEscaping:
                        is_in_code = (self.is_in_code_block or self.__emphases_writer.is_in_inline_code)
                        if (not is_in_code) and (not self.__writer.use_html_syntax) and markdownutil.is_escapable_markup_character(c):
                            self.current_line.append(BackslashChar)

                self.current_line.append(fontutil.unicode_to_symbol(c))

    @property
    def atx_heading_level(self) -> int:
        if self.__atx_heading is not None:
            return int(self.__atx_heading.style_identifier)
        return 0

    @property
    def block_parser(self) -> BlockParser:
        if self.__block_parser is None:
            self.__block_parser = BlockParser()
        return self.__block_parser

    @property
    def current_line(self) -> StringBuilder:
        return self.__content_lines.current_line

    @property
    def direct_list_label(self) -> str:
        if self.__direct_list_label is None:
            # WORDSNET-21727 There can be situation when there are numbered styles, but no one of them is started
            # from 'List' and no direct listId is specified at the paragraph. In this case the paragraph is
            # still numbered and we need to set direct list label.
            if self.__paragraph.para_pr.contains(paraattr.ListId):
                # 1) If list is defined in direct attributes, then just use it.
                self.__direct_list_label = self.get_list_label(self.__paragraph.para_pr)
            else:
                # 2) Otherwise, lets check that there is at least one numbered style with name started with 'List'.
                # In this case the paragraph numbering will be accounted for such style and the label is added
                # into mListStylesLabels (i.e. no need to set any direct list label, it is empty string).
                list_id = 0
                style = self.__paragraph.paragraph_style
                while style is not None:
                    if style.para_pr.contains(paraattr.ListId):
                        cur_list_id = style.para_pr.list_id
                        # Remember first occurred listId to avoid getting it below one more time.
                        if list_id == 0:
                            list_id = cur_list_id

                        # WORDSNET-22782 Check also whether style is set explicitly to not a list item.
                        if (cur_list_id == 0) or style.name.startswith(markdownutil.ListStyleName):
                            self.__direct_list_label = ""
                            break

                    style = style.get_base_style()

                # 3) But if there is no numbered style with name started with 'List', there still can
                # be numbered style. Such style is not accounted in mListStylesLabels, but the paragraph
                # is obviously numbered. In this case we should account it in a direct list label.
                if self.__direct_list_label is None:
                    self.__direct_list_label = self.get_list_label(list_id, self.list_level)

            if (len(self.__direct_list_label) > 0) and stringutil.contains_only_whitespaces(self.__direct_list_label):
                self.__direct_list_label = ""

        return self.__direct_list_label

    @property
    def document(self) -> DocumentBase:
        return self.__writer.document

    @property
    def first_non_blank_label_level(self) -> int:
        labels = self.list_labels
        for i in range(len(labels)):
            if not stringutil.contains_only_whitespaces(labels[i]):
                return i

        return -1

    def get_block_type(self, text: str) -> BlockType:
        return self.block_parser.parse(text, 0).type_

    @staticmethod
    def get_list_item_source(node: Node) -> Paragraph:
        if (node.node_type == NodeType.Paragraph) and node.is_list_item:
            return node

        # WORDSNET-26133 Consider also 'Markdown' list item.
        left_indent = markdownutil.get_left_indent(node)
        if left_indent == -1:
            return None

        prev_node = node.previous_sibling
        while prev_node is not None:
            prev_left_indent = markdownutil.get_left_indent(prev_node)
            if prev_left_indent == -1:
                return None

            # WORDSNET-26757 Allow non-strict comparision with specified allowed deviation.
            if prev_left_indent == 0:
                if left_indent == 0:
                    quotient = float("nan")
                else:
                    quotient = float("inf") if left_indent > 0 else float("-inf")
            else:
                quotient = float(left_indent) / prev_left_indent
            deviation = abs(100.0 - quotient * 100.0)
            if deviation > MarkdownParagraphWriter.__max_left_indent_deviation_percent:
                return None

            if (prev_node.node_type == NodeType.Paragraph) and prev_node.is_list_item:
                return prev_node

            prev_node = prev_node.previous_sibling

        return None

    @overload
    def get_list_label(self, paraPr: ParaPr, /) -> str: ...
    @overload
    def get_list_label(self, listId: int, levelNumber: int, /) -> str: ...
    def get_list_label(self, paraPr: ParaPr | int, levelNumber: int = ..., /) -> str:
        if levelNumber is ...:
            return self.get_list_label(paraPr.list_id, paraPr.list_level)

        list_id = paraPr
        if (list_id == 0) or (self.__writer.save_options.list_export_mode == MarkdownListExportMode.PlainText):
            return ""

        # WORDSNET-22782 Consider style reference.
        list_ = self.document.lists.fetch_list_by_list_id_resolve_style_reference(list_id)

        is_bullet_list = (list_.list_def.levels[0].number_style == NumberStyle.Bullet)

        # WORDSNET-20409 Lists are not allowed inside tables,
        # so take actual list label of the numbered paragraph.
        if self.is_in_cell and not is_bullet_list:
            self.__writer.update_list_labels()
            label = self.__paragraph.list_label.label_string
            return ("" if label is None else label) + " "

        # WORDSNET-27265 Added resilience by fetching list level instead of getting it directly by index.
        if is_bullet_list:
            list_level = list_.list_def.levels.fetch_list_level(0)
        else:
            list_level = list_.list_def.levels.fetch_list_level(levelNumber)

        number_format = list_level.number_format
        if len(number_format) <= 0:
            return ""

        list_marker_char = number_format[len(number_format) - 1]

        if is_bullet_list:
            marker = markdownutil.to_bullet_list_marker(list_marker_char)
        else:
            marker = markdownutil.to_ordered_list_marker(list_marker_char)

        start_at = "" if is_bullet_list else formatterpal.int_to_str(list_level.start_at)

        return f"{start_at}{markdownutil.list_marker_to_char(marker)} "

    def get_missed_list_levels_count(self) -> int:
        labels_count = len(self.list_styles_labels)
        if self.has_direct_list_label:
            labels_count += 1

        missed_list_levels_count = (self.list_level + 1) - labels_count

        # There can be numbering specified only in list style, when direct numbering is missed. Or even list style
        # without numbering (it has 'List' in abbreviation, but the numbering is not specified).
        # In all such cases we treat it as there are no missed styles.
        return max(0, missed_list_levels_count)

    def get_paragraph_writer_by_node(self, paragraph: Paragraph) -> MarkdownParagraphWriter:
        if paragraph is None:
            return None

        if self.__paragraph is paragraph:
            return self

        prev_writer = self.__prev_paragraph_writer
        while prev_writer is not None:
            if prev_writer.__paragraph is paragraph:
                return prev_writer

            prev_writer = prev_writer.__prev_paragraph_writer

        return None

    def get_prev_list_item_writer(self) -> MarkdownParagraphWriter:
        prev_node = self.__paragraph.previous_sibling
        if prev_node is None:
            return None
        prev_list_item = self.get_list_item_source(prev_node)
        return self.get_paragraph_writer_by_node(prev_list_item)

    @property
    def has_direct_list_label(self) -> bool:
        return (len(self.direct_list_label) > 0) and not stringutil.contains_only_whitespaces(self.direct_list_label)

    @property
    def has_ordered_number_style(self) -> bool:

        list_id = self.__paragraph.para_pr.list_id
        # WORDSNET-23981 Get list considering style reference.
        list_ = self.document.lists.fetch_list_by_list_id_resolve_style_reference(list_id)

        return (list_.list_def.levels[0].number_style == NumberStyle.Arabic)

    def init(self) -> None:
        # Iterate over all styles to restore markdown feature blocks.
        style = self.__paragraph.paragraph_style
        while style is not None:
            block_type = markdownutil.to_block_type(style)
            if block_type in (BlockType.BulletListItem, BlockType.OrderedListItem):
                # WORDSNET-24544 A new save option is introduced, consider it.
                if self.__writer.save_options.list_export_mode != MarkdownListExportMode.PlainText:
                    if len(self.list_styles_labels) == 0:
                        self.__first_list_style_label_position = self.__styles_markers.length

                    list_label = self.get_list_label(style.para_pr)
                    self.__styles_markers.append(list_label)

                    if len(list_label) > 0:
                        self.list_styles_labels.append(list_label)

                    if self.__start_at == 0:
                        list_ = style.get_list_internal()
                        if list_ is not None:
                            level_number = int(style.fetch_para_attr(paraattr.ListLevel))
                            level = list_.list_levels[level_number]
                            self.__start_at = level.start_at
            elif block_type == BlockType.Quote:
                self.__styles_markers.append('>')
                # Do not separate quote marks with space inside an opening quote sequence.
                next_block_type = markdownutil.to_block_type(style.get_base_style())
                if next_block_type != BlockType.Quote:
                    self.__styles_markers.append(' ')

                self.__quote_level += 1
            elif block_type == BlockType.AtxHeading:
                # WORDSNET-25705 Do not override first occurred Heading style with any possible parent Heading style.
                if self.__atx_heading is None:
                    self.__atx_heading = style
            elif block_type == BlockType.FencedCode:
                self.__fenced_code = style
            elif block_type == BlockType.IndentedCode:
                self.__is_indented_code = True
            elif block_type == BlockType.SetextHeading:
                self.__is_setext_heading = True

            style = style.get_base_style()

        # WORDSNET-19780 Append BlockQuote defined in HtmlBlock of the paragraph, if any.
        if self.__paragraph.html_block_quote_level > 0:
            self.__quote_level = self.__paragraph.html_block_quote_level - 1

            block_quote = StringBuilder('>' * self.__paragraph.html_block_quote_level)
            block_quote.append(' ')

            self.__styles_markers.insert(0, block_quote.to_string())

        if self.__writer.save_options.list_export_mode == MarkdownListExportMode.MarkdownSyntax:
            if self.__start_at == 0:
                list_level = self.__paragraph.get_list_level(False)
                if list_level is not None:
                    self.__start_at = list_level.start_at

            # Need this update to determine properly either we need paragraph break in IsNeedParagraphBreak.
            # We should rework it there some day to remove this call.
            self.update_list_labels()

        self.__parent_footnote = self.__writer.footnote_writer.footnote

    @property
    def is_empty(self) -> bool:
        return self.__paragraph.is_empty_or_contains_only_cross_annotation

    @property
    def is_fenced_code(self) -> bool:
        return self.__fenced_code is not None

    @property
    def is_heading(self) -> bool:
        return self.atx_heading_level > 0

    @property
    def is_horizontal_rule(self) -> bool:
        if self.__paragraph is None:
            return False

        first_child = self.__paragraph.first_child
        if (first_child is None) or (first_child.node_type != NodeType.Shape):
            return False

        horizontal_rule = first_child.horizontal_rule
        if horizontal_rule is None:
            return False

        return horizontal_rule.on

    @property
    def is_in_cell(self) -> bool:
        return self.__paragraph.is_in_cell

    @property
    def is_in_code_block(self) -> bool:
        return self.is_fenced_code or self.is_indented_code

    @property
    def is_in_footnote(self) -> bool:
        return self.__parent_footnote is not None

    @property
    def is_indented_code(self) -> bool:
        return self.__is_indented_code

    @property
    def is_list_item(self) -> bool:
        return self.__paragraph.is_list_item

    @property
    def is_markdown_list_item(self) -> bool:
        return self.is_list_item or self.is_same_left_indent_as_previous_list_item

    @property
    def is_need_paragraph_break(self) -> bool:
        # Don't add blank line if it is a very first paragraph.
        if self.__prev_paragraph_writer is None:
            return False

        # GitLab (as well as some other editors), which we try to mimic,
        # does not require the break between paragraphs in footnote definitions.
        # But note, it is required for multiline definitions.
        if self.is_in_footnote:
            return False

        # There cannot be multiple paragraphs within cell in markdown format
        # (multiline can be achieved through the inline html blocks <p>, <br>).
        if self.is_in_cell:
            return False

        # If this is already a blank line, i.e. separator itself,
        # then there is no need to separate it once again.
        if self.is_empty:
            return False

        # If previous paragraph is already a blank line, i.e. separator itself,
        # then there is no need to separate it once again.
        if self.__prev_paragraph_writer.is_empty:
            return False

        # There is no need to add a blank line before or after Heading because it is not appendable by spec.
        if self.is_heading or self.__prev_paragraph_writer.is_heading:
            return False

        # No need to separate Quotes when previous quote has less level.
        if self.quote_level > self.__prev_paragraph_writer.quote_level:
            return False

        # There is no need to add a blank line after HorizontalRule because it is not appendable by spec.
        if self.__prev_paragraph_writer.is_horizontal_rule:
            return False

        # There is no need to add a blank line before FencedCode.
        if self.is_fenced_code:
            return False

        # There is no need to add a blank line after IndentedCode because it is not appendable by spec.
        if self.__prev_paragraph_writer.is_indented_code:
            return False

        if self.__prev_paragraph_writer.is_list_item:
            # A horizontal rule cannot be appended to a list item.
            if self.is_horizontal_rule:
                return False

            if self.is_list_item:
                # When appending an ordered list that does not start at '1'
                # we need a blank line. Otherwise, it can break the paragraph itself.
                if ((self.has_ordered_number_style and self.__prev_paragraph_writer.has_ordered_number_style)
                        and (self.first_non_blank_label_level > self.__prev_paragraph_writer.first_non_blank_label_level)
                        and (self.__start_at != 1)):
                    return True

                # When current list can be determined unambiguously (it has non-empty label),
                # then we do not need an additional blank line.
                if self.has_direct_list_label or (self.get_missed_list_levels_count() == 0):
                    return False

        return True

    @property
    def is_same_left_indent_as_previous_list_item(self) -> bool:
        previous_sibling = self.__paragraph.previous_sibling
        return (previous_sibling is not None) and (self.get_list_item_source(previous_sibling) is not None)

    @property
    def list_labels(self) -> list[str]:
        if self.__list_labels is None:
            self.__list_labels = [None] * 9

        return self.__list_labels

    @property
    def list_level(self) -> int:
        if self.__list_level == -1:
            # WORDSNET-26133 Consider also 'Markdown' list item.
            list_item = self.get_list_item_source(self.__paragraph)
            if list_item is not None:
                self.__list_level = int(list_item.fetch_para_attr(paraattr.ListLevel, RevisionsView.Original))

        return self.__list_level

    @property
    def list_styles_labels(self) -> list[str]:
        if self.__list_styles_labels is None:
            self.__list_styles_labels = []

        return self.__list_styles_labels

    @property
    def quote_level(self) -> int:
        return self.__quote_level

    def update_list_labels(self) -> None:
        missed_list_levels_count = self.get_missed_list_levels_count()

        prev_list_item_writer = self.get_prev_list_item_writer()
        if prev_list_item_writer is not None:
            # Update missed list levels with blank label.
            for i in range(missed_list_levels_count):
                prev_label = prev_list_item_writer.list_labels[i]
                self.list_labels[i] = "" if prev_label is None else (' ' * len(prev_label))

        # Update labels from the List styles of the paragraph.
        for i in range(missed_list_levels_count, len(self.list_styles_labels)):
            self.list_labels[i] = self.list_styles_labels[i]

        # At last, update direct list label.
        if self.has_direct_list_label:
            self.list_labels[self.list_level] = self.direct_list_label

    def wrap_into_inline_code(self) -> None:
        # Do not wrap if this is inside another code block already.
        if self.is_fenced_code or self.is_indented_code:
            return

        self.current_line.insert(0, InlineCodeDelimiter.Character)
        self.current_line.append(InlineCodeDelimiter.Character)