from __future__ import annotations
from aspose.words_foss.rw.txt.writer.txtwriter_partial_part_1 import TxtWriter_partial_part_1
import re

from aspose.foundation.base import debug
from aspose.words_foss.model.text.comment import Comment
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.tables.table import Table
from aspose.words_foss.rw.txt.writer.txtwriterbase import TxtWriterBase
from aspose.words_foss.model.text import controlchar
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.bidi import unicodecharacterdataresolver
    from aspose.foundation.collections import stackextension
    from aspose.foundation.fonts import fontutil
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.lists.listlabel import ListLabel
    from aspose.words_foss.model.lists.listnumberstate import ListNumberState
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.saving.txtsaveoptions import TxtSaveOptions
    from aspose.words_foss.rw.txt.writer.txttablebuilder import TxtTableBuilder
    from aspose.words_foss.model.document.visitoraction import VisitorAction
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.text import inlinehelper
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.warnings import warningutil
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    unicodecharacterdataresolver = _lazy_import(globals(), 'unicodecharacterdataresolver', 'aspose.foundation.bidi', 'unicodecharacterdataresolver')
    stackextension = _lazy_import(globals(), 'stackextension', 'aspose.foundation.collections', 'stackextension')
    fontutil = _lazy_import(globals(), 'fontutil', 'aspose.foundation.fonts', 'fontutil')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    TxtTableBuilder = _lazy_import(globals(), 'TxtTableBuilder', 'aspose.words_foss.rw.txt.writer.txttablebuilder', 'TxtTableBuilder')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    inlinehelper = _lazy_import(globals(), 'inlinehelper', 'aspose.words_foss.model.text', 'inlinehelper')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    warningutil = _lazy_import(globals(), 'warningutil', 'aspose.words_foss.model.warnings', 'warningutil')


class TxtWriter(TxtWriter_partial_part_1, TxtWriterBase):
    __regex_breaks: re.Pattern[str] = re.compile(
        "(" + controlchar.LineBreak + ")|"
        + "(" + controlchar.PageBreak + ")|"
        + "([^" + controlchar.LineBreak + controlchar.PageBreak + "]*)",
        re.DOTALL,
    )
    __simplified_bullets_characters: list[str] = [
        '*', '>', '+', '-', 'o', '>', '+', '-', 'o',
    ]

    def __init__(self) -> None:
        super().__init__()
        self.__table_builder_stack: list[TxtTableBuilder] = []
        self.__cached_list_labels_stack: list[ListLabel] = []
        # WORDSNET-455 and 4821 When user calls Run.ToTxt, then this stack is empty and it causes an exception.
        # The list was populated only when processing paragraph start and of course customer can just call Run.ToTxt.
        # So we push just one dummy item to the stack and it works.
        self.__cached_list_labels_stack.append(None)
        self.__cur_position: int = 0
        self.__cur_word: StringBuilder = StringBuilder()
        self.__block_quote_level: int = 0

    def after_node_accepted(self, node: Node) -> None:
        super().after_node_accepted(node)

        if (not node.is_removed and self.save_options.preserve_table_layout
                and (node.node_type == NodeType.Cell or node.node_type == NodeType.Row)):
            table = node.parent_table
            self.visit_table_end(table)

    def append_break(self, value: str) -> None:
        if not stringutil.has_chars(value):
            return

        self.flush_cur_word()

        first = value[0]
        if first == controlchar.LineBreakChar:
            self.append_text_value(controlchar.CrLf)
        elif first == controlchar.PageBreakChar:
            # WORDSNET-13598 Remove 0x0C (page break) character from output while
            # saving to text file.
            # WORDSNET-14405 Page breaks are written optionally.
            if self.save_options.force_page_breaks:
                self.append_text_value(controlchar.PageBreak)
        else:
            call_back = self.document.warning_callback
            warningutil.warn_unexpected(
                call_back,
                WarningSource.Text,
                warningstrings.UnexpectedBreak,
            )

        self.__cur_position = 0

    def append_text(self, text: str) -> None:
        # WORDSNET-13651 Field argument passed as text parameter is null.
        # It is raises "ArgumentNullException" while trying to find matches using regular expressions.
        if not text:
            return

        matches = list(TxtWriter.__regex_breaks.finditer(text))

        for match in matches:
            group_count = len(match.groups())
            index = TxtWriter.get_first_numbered_group(match)
            index = index if index > 0 else group_count

            is_text_group = index == group_count

            if is_text_group:
                self.append_text_value(match.group(group_count) or '')
            else:
                self.append_break(match.group(index) or '')

    def append_text_bi_di_aware(self, text: str, run: Run) -> None:
        if not stringutil.has_chars(text):
            return

        bidi_mark = (
            controlchar.RightToLeftMarkChar
            if inlinehelper.get_bool(run, fontattr.Bidi)
            else controlchar.LeftToRightMarkChar
        )

        if TxtWriter.is_need_bi_di_mark(text, run, True):
            self.builder.append(bidi_mark)

        self.append_text(text)

        if TxtWriter.is_need_bi_di_mark(text, run, False):
            self.builder.append(bidi_mark)

    def append_text_final(self, text: str) -> None:
        if text == self.save_options.paragraph_break:
            self.flush_cur_word()
            self.builder.append(text)
            self.__cur_position = 0
        else:
            # WORDSNET-19780 Append BlockQuote defined in HtmlBlock of the paragraph, if any.
            # IN. I think we should write it only once even when line is split due to limit of max page size.
            if self.is_at_start and self.__block_quote_level > 0:
                self.builder.append('>' * self.__block_quote_level + ' ')

            # C# iterates UTF-16 code units; the builder holds them the same way.
            units = StringBuilder().append(text)
            for k in range(units.length):
                cur_char = fontutil.unicode_to_symbol(units[k])
                if self.save_options.max_characters_per_line < 1:
                    # The number of characters in line is not limited, so just append "as is".
                    self.builder.append(cur_char)
                else:
                    # The number of characters in line is limited,
                    # so let's first split by words to try fit them in a single line.
                    if cur_char.isalpha() or cur_char.isdecimal():
                        self.__cur_word.append(cur_char)
                    else:
                        self.flush_cur_word()
                        if self.__cur_position == self.save_options.max_characters_per_line:
                            self.builder.append(self.save_options.paragraph_break)
                            self.__cur_position = 0

                        self.builder.append(cur_char)
                        self.__cur_position += 1

    def append_text_value(self, value: str) -> None:
        if not stringutil.has_chars(value):
            return

        if self.save_options.preserve_table_layout and self.is_in_table:
            self.table_builder.append_text(value)
        else:
            self.append_text_final(value)

    def before_node_accepted(self, node: Node) -> None:
        super().before_node_accepted(node)

        if (not node.is_removed and self.save_options.preserve_table_layout
                and (node.node_type == NodeType.Cell or node.node_type == NodeType.Row)):
            table = node.parent_table
            self.visit_table_start(table)

    def build_list_label(self, listLabel: ListLabel) -> str:
        # WORDSNET-17778 The ListIndentation option is introduced.
        indent = self.save_options.list_indentation.get_indent(listLabel.list_level.level_number)

        if self.save_options.simplify_list_labels:
            label = TxtWriter.build_simplified_list_label(listLabel.number_state)
        else:
            label = listLabel.label_string_original

        return indent + label

    @staticmethod
    def build_simplified_list_label(state: ListNumberState) -> str:
        builder = StringBuilder()

        level_pr = state.get_list_level()

        if level_pr.number_style == NumberStyle.Bullet:
            for j in range(level_pr.level_number):
                builder.append("  ")
            builder.append(TxtWriter.__simplified_bullets_characters[level_pr.level_number])
        else:  # If curListLevel.NumberStyle is any numbered format.
            for j in range(level_pr.level_number + 1):
                builder.append(state.get_number(j))
                builder.append('.')

        return builder.to_string()

    def flush_cur_word(self) -> None:
        if self.__cur_word.length == 0:
            return

        # If number of characters in line is not limited, then just append a whole word.
        if self.save_options.max_characters_per_line < 1:
            self.builder.append(self.__cur_word)
            return

        # Otherwise, check if the word can fit entirely in a current line.
        if (self.__cur_position + self.__cur_word.length) <= self.save_options.max_characters_per_line:
            # If so, then just append it.
            self.builder.append(self.__cur_word)
            self.__cur_position += self.__cur_word.length
        else:
            # Otherwise, check if word can fit in the line at all.
            if self.__cur_word.length <= self.save_options.max_characters_per_line:
                # As the word can not fit in the current line,
                # then we start a new one, where the word can definitely fit.
                self.builder.append(self.save_options.paragraph_break)
                self.builder.append(self.__cur_word)
                self.__cur_position = self.__cur_word.length
            else:
                # If we here, then the word can not fit in the line at all (its length greater,
                # than allowed length of line). In this case, write word by characters as much,
                # as can fit in the line.
                i = 0
                while i < self.__cur_word.length:
                    if self.__cur_position == self.save_options.max_characters_per_line:
                        self.builder.append(self.save_options.paragraph_break)
                        self.__cur_position = 0

                    self.builder.append(self.__cur_word[i])
                    i += 1
                    self.__cur_position += 1

        self.__cur_word.length = 0

    @staticmethod
    def get_first_numbered_group(groups: re.Match) -> int:
        # There are expected initialized group object which contains
        # at least one numbered (unnamed) group.

        index = 0

        for i in range(1, len(groups.groups()) + 1):
            index = i if groups.group(i) is not None else index

        return index

    @property
    def is_at_start(self) -> bool:
        builder = self.builder
        if builder.length == 0:
            return True

        last_char = builder[builder.length - 1]
        return last_char in ('\n', '\v', '\f')

    @property
    def is_in_table(self) -> bool:
        return len(self.__table_builder_stack) > 0

    @staticmethod
    def is_need_bi_di_mark(text: str, run: Run, isBefore: bool) -> bool:

        # Don't add a BiDi mark, if edge character of text has Strong Unicode type.
        text_units = StringBuilder().append(text)
        run_length = StringBuilder().append(run.text).length
        c = text_units[0] if isBefore else text_units[run_length - 1]
        if unicodecharacterdataresolver.is_strong_bidi_character_type(c):
            return False

        if isBefore:
            sibling_run = run.previous_sibling_of_type(NodeType.Run)
        else:
            sibling_run = run.next_sibling_of_type(NodeType.Run)

        # Add a BiDi mark to a very first/last run.
        if sibling_run is None:
            return True

        is_bidi_run = inlinehelper.get_bool(run, fontattr.Bidi)
        is_bidi_sibling_run = inlinehelper.get_bool(sibling_run, fontattr.Bidi)

        # Add a BiDi mark, if run of text and its sibling have different BiDi.
        return is_bidi_run != is_bidi_sibling_run

    @property
    def save_options(self) -> TxtSaveOptions:
        return self.save_options_base

    @property
    def table_builder(self) -> TxtTableBuilder:
        return stackextension.top(self.__table_builder_stack)

    def visit_comment_start(self, comment: Comment) -> VisitorAction:
        # WORDSNET-25287 Put comment into a separate line.
        builder = self.builder
        if (builder.length > 0 and builder[builder.length - 1] != '\r'
                and builder[builder.length - 1] != '\n'):
            self.append_text(self.save_options.paragraph_break)

        return VisitorAction.Continue

    def visit_table_end(self, table: Table) -> VisitorAction:
        if self.save_options.preserve_table_layout and len(self.__table_builder_stack) == 1:
            # Add table lines.
            lines = self.table_builder.lines
            for i in range(lines.count):
                line = lines[i]
                self.append_text_final(line.to_string())
                self.append_text_final(self.save_options.paragraph_break)

        self.__table_builder_stack.pop()
        return VisitorAction.Continue

    def visit_table_start(self, table: Table) -> VisitorAction:
        self.__table_builder_stack.append(
            TxtTableBuilder(table, self.table_builder, self.save_options)
        )
        return VisitorAction.Continue