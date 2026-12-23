from __future__ import annotations
from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.fields.fields.indexandtables.fieldindexandtablesutil import FieldIndexAndTablesUtil
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.nodes.node import Node
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    FieldIndexAndTablesUtil = _lazy_import(globals(), 'FieldIndexAndTablesUtil', 'aspose.words_foss.model.fields.fields.indexandtables.fieldindexandtablesutil', 'FieldIndexAndTablesUtil')
    Inline = _lazy_import(globals(), 'Inline', 'aspose.words_foss.model.text.inline', 'Inline')


class TocEntryNodeModifier(INodeModifier):
    def __init__(self, preserveTabs: bool, preserveLineBreaks: bool, entryLevel: int, isTableOfFigures: bool) -> None:
        self.__run_with_tab = None
        self.__not_whitespace_reached = False
        self.__trailing_whitespace_runs = []
        self.__first_trailing_whitespace_char_position = -1
        self.__preserve_tabs = preserveTabs
        self.__preserve_line_breaks = preserveLineBreaks
        self.__entry_level = entryLevel
        self.__is_table_of_figures = isTableOfFigures

    def ensure_entry_tab_stop(self) -> None:
        if self.__run_with_tab is not None and self.__run_with_tab.parent_node is not None:
            tab_index = self.__run_with_tab.text.find(controlchar.Tab)
            self.__run_with_tab.split_after(tab_index + 1)
            self.__run_with_tab.split_before(tab_index)

            if self.__run_with_tab.font.style_identifier == StyleIdentifier.Hyperlink:
                self.__run_with_tab.run_pr.remove(fontattr.Istd)

            FieldIndexAndTablesUtil.ensure_toc_entry_tab_stop(
                self.__run_with_tab, self.__entry_level, self.__is_table_of_figures)

    def finalize_entry(self) -> None:
        self.trim_trailing_whitespaces()
        self.ensure_entry_tab_stop()

    def find_possible_trailing_whitespaces(self, run: Run) -> None:
        if not self.__not_whitespace_reached:
            return

        is_trailing_whitespace = False
        text = run.text
        for i, c in enumerate(text):
            if stringutil.is_white_space(ord(c)):
                is_trailing_whitespace = True
                if self.__first_trailing_whitespace_char_position == -1:
                    self.__first_trailing_whitespace_char_position = i
            else:
                is_trailing_whitespace = False
                self.process_not_white_space()

        if is_trailing_whitespace:
            self.__trailing_whitespace_runs.append(run)

    def modify(self, referenceNode: Node, nodeToModify: Node, modifyChildren: bool, cloningListener: INodeCloningListener) -> Node:
        # WORDSNET-26724 Skip deleted nodes.
        # WORDSNET-20677 Skip hidden nodes.
        # WORDSNET-8839 Use referenceNode instead of nodeToModify in this fix, because nodeToModify have no parent,
        # which leads to incorrect determining of toggle attributes.
        inline = referenceNode if isinstance(referenceNode, Inline) else None
        if inline is not None and inline.is_hidden_or_deleted:
            return None

        node_type = nodeToModify.node_type

        if node_type == NodeType.Run:
            run = nodeToModify
            run = self.trim_white_spaces(run)
            self.modify_run_text(run)
            return run

        # WORDSNET-26724 Skip comment ranges and comments.
        # WORDSNET-5485 Skip footnote nodes.
        if node_type in (NodeType.CommentRangeStart, NodeType.Comment, NodeType.CommentRangeEnd, NodeType.Footnote):
            return None

        if node_type in (NodeType.Shape, NodeType.GroupShape):
            shape = nodeToModify
            if not shape.is_inline:
                return None

            self.process_not_white_space()
            return nodeToModify

        if node_type == NodeType.SpecialChar:
            self.process_not_white_space()
            return None

        # Do not modify other nodes
        self.process_not_white_space()
        return nodeToModify

    def modify_run_text(self, run: Run) -> None:
        if run is None:
            return

        builder = StringBuilder()

        for c in run.text:
            # WORDSNET-15774 Do not copy page breaks to the TOC.
            # WORDSNET-24890 Do not copy column breaks either.
            if c == controlchar.PageBreakChar or c == controlchar.ColumnBreakChar:
                continue

            # OOXML specs says "Preserves tab entries within table entries" while Word always copies tab characters,
            # but when \w is specified, it does not copy tab properties. Strange behavior, I prefer simply replace
            # with a space or preserve, just like for line breaks.
            should_replace_tab = self.should_replace_tab(c, run)
            should_replace_line_break = self.should_replace_line_break(c)

            if should_replace_tab or should_replace_line_break:
                builder.append(' ')
            else:
                builder.append(c)

        run.text = builder.to_string()

    def process_not_white_space(self) -> None:
        self.__not_whitespace_reached = True
        self.__trailing_whitespace_runs.clear()
        self.__first_trailing_whitespace_char_position = -1

    def should_replace_line_break(self, c: str) -> bool:
        return c == controlchar.LineBreakChar and not self.__preserve_line_breaks

    def should_replace_tab(self, c: str, run: Run) -> bool:
        if c != controlchar.TabChar:
            return False

        if self.__preserve_tabs:
            return False

        if self.__run_with_tab is not None:
            return True

        self.__run_with_tab = run
        return False

    def trim_leading_whitespaces(self, run: Run) -> Run:
        if self.__not_whitespace_reached:
            return run

        leading_whitespace_char_count = 0
        for c in run.text:
            if stringutil.is_white_space(ord(c)):
                leading_whitespace_char_count += 1
            else:
                self.process_not_white_space()
                break

        if leading_whitespace_char_count == len(run.text):
            return None

        if leading_whitespace_char_count > 0:
            run.text = run.text[leading_whitespace_char_count:]

        return run

    def trim_trailing_whitespaces(self) -> None:
        for index in range(len(self.__trailing_whitespace_runs)):
            run = self.__trailing_whitespace_runs[index]
            if index != 0 or self.__first_trailing_whitespace_char_position == 0:
                run.remove()
            else:
                run.cut_text(0, self.__first_trailing_whitespace_char_position, False)

    def trim_white_spaces(self, run: Run) -> Run:
        run = self.trim_leading_whitespaces(run)
        self.find_possible_trailing_whitespaces(run)
        return run