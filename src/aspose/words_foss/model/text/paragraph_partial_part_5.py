from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.styles import styleindex
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
    from aspose.words_foss.model.text.paragraph import Paragraph
    from aspose.words_foss.model.text.run import Run
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.document.visitoraction import VisitorAction


class Paragraph_partial_part_5:
    def accept(self, visitor: DocumentVisitor) -> bool:
        return self.accept_core(visitor)

    def accept_end(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_paragraph_end(self)

    def accept_start(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_paragraph_start(self)

    @property
    def break_is_style_separator(self) -> bool:
        from aspose.words_foss.model.text import inlinehelper

        run_pr = self._Paragraph__paragraph_break_run_pr
        return (inlinehelper.get_bool(run_pr, fontattr.Hidden)
                and inlinehelper.get_bool(run_pr, fontattr.SpecialHidden))

    def clone_list_label_string_and_value_if_needed(self, other: Paragraph) -> None:
        if other.list_label.label_fragments is not None and other.list_label.number_state is not None:
            self.list_label.set_label_string_and_value(
                other.list_label.label_fragments,
                other.list_label.label_arabic_numbers,
                other.list_label.number_state.snapshot(),
                RevisionsView.Original,
            )
        if other.list_label.label_fragments_final is not None and other.list_label.number_state_final is not None:
            self.list_label.set_label_string_and_value(
                other.list_label.label_fragments_final,
                other.list_label.label_arabic_numbers_final,
                other.list_label.number_state_final.snapshot(),
                RevisionsView.Final,
            )

    @staticmethod
    def consider_in_min_max_font_size(attrSource: IRunAttrSource, minFontSize: float, maxFontSize: float, sizeCanChange: bool) -> tuple[float, float, bool]:
        direct_size = attrSource.get_direct_run_attr(fontattr.Size)
        cur_size = convertutilcore.half_point_to_point(
            int(direct_size if direct_size is not None else attrSource.fetch_inherited_run_attr(fontattr.Size)))

        minFontSize = min(cur_size, minFontSize)
        maxFontSize = max(cur_size, maxFontSize)

        if not sizeCanChange:
            sizeCanChange = direct_size is not None
            if not sizeCanChange:
                istd_obj = attrSource.get_direct_run_attr(fontattr.Istd)
                sizeCanChange = istd_obj is not None and int(istd_obj) != styleindex.DefaultParagraphFont
        return minFontSize, maxFontSize, sizeCanChange

    def expand_paragraph_break_run_pr(self, dstRunPr: RunPr, flags: RunPrExpandFlags) -> None:
        from aspose.words_foss.model.text import inlinehelper

        inlinehelper.expand_run_pr(self, dstRunPr, flags)

    def fetch_inherited_run_attr(self, key: int) -> object:
        value = self.paragraph_break_character_style.get_font_attr(key, False)
        if value is not None:
            return value
        return self.paragraph_style.get_font_attr(key, True)

    @overload
    def get_direct_run_attr(self, key: int, /) -> object: ...
    @overload
    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        if revisionsView is ...:
            return self.get_direct_run_attr(key, RevisionsView.Original)
        return self._Paragraph__paragraph_break_run_pr.get_direct_attr(key, revisionsView)

    def get_expanded_paragraph_break_run_pr(self, flags: RunPrExpandFlags) -> RunPr:
        from aspose.words_foss.model.text.runpr import RunPr

        dst_run_pr = RunPr()
        self.expand_paragraph_break_run_pr(dst_run_pr, flags)
        return dst_run_pr

    @overload
    def get_last_run(self) -> Run: ...
    @overload
    def get_last_run(self, skipEmpty: bool, /) -> Run: ...
    def get_last_run(self, skipEmpty: bool = ..., /) -> Run:
        if skipEmpty is ...:
            skipEmpty = False
        last_run = None
        node = self.first_non_markup_descendant
        while node is not None:
            if node.node_type == NodeType.Run and (not skipEmpty or bool(node.get_text())):
                last_run = node
            node = node.next_non_markup_node_limited
        return last_run

    def get_min_max_font_size(self) -> tuple[float, float, bool]:
        from aspose.words_foss.model.text.inline import Inline

        minFontSize = 2147483647.0
        maxFontSize = 0.0
        sizeCanChange = False
        node = self.first_non_markup_descendant
        while node is not None:
            if isinstance(node, Inline):
                minFontSize, maxFontSize, sizeCanChange = self.consider_in_min_max_font_size(
                    node, minFontSize, maxFontSize, sizeCanChange)
            node = node.next_non_markup_node_limited

        # If the paragraph is empty, the paragraph mark itself dictates the font size.
        if maxFontSize == 0:
            minFontSize, maxFontSize, sizeCanChange = self.consider_in_min_max_font_size(
                self, minFontSize, maxFontSize, sizeCanChange)
        return minFontSize, maxFontSize, sizeCanChange

    @property
    def is_delete_revision(self) -> bool:
        return self._Paragraph__paragraph_break_run_pr.has_delete_revision

    @property
    def is_end_of_comment(self) -> bool:
        from aspose.words_foss.model.text.comment import Comment

        parent = self.first_non_markup_parent_node
        return isinstance(parent, Comment) and self is parent.last_non_markup_composite_descendant

    @property
    def is_end_of_footnote(self) -> bool:
        from aspose.words_foss.model.footnotes.footnote import Footnote

        parent = self.first_non_markup_parent_node
        return isinstance(parent, Footnote) and self is parent.last_non_markup_composite_descendant

    @property
    def is_end_of_note_separator(self) -> bool:
        from aspose.words_foss.model.footnotes.footnoteseparator import FootnoteSeparator

        # All note separator types are stored under FootnoteSeparator in the model.
        parent = self.first_non_markup_parent_node
        return isinstance(parent, FootnoteSeparator) and self is parent.last_non_markup_composite_descendant

    @property
    def is_end_of_row(self) -> bool:
        return self.is_end_of_cell and self.parent_cell.is_last_cell

    @property
    def is_end_of_table(self) -> bool:
        return self.is_end_of_row and self.parent_row.is_last_row

    @property
    def is_end_of_textbox(self) -> bool:
        from aspose.words_foss.model.drawing.shape import Shape

        parent = self.first_non_markup_parent_node
        return isinstance(parent, Shape) and parent.last_non_markup_composite_descendant is self

    @property
    def is_in_cell(self) -> bool:
        from aspose.words_foss.model.tables.cell import Cell

        return isinstance(self.first_non_markup_parent_node, Cell)

    @property
    def is_insert_revision(self) -> bool:
        return self._Paragraph__paragraph_break_run_pr.has_insert_revision

    @property
    def is_move_from_revision(self) -> bool:
        return self._Paragraph__paragraph_break_run_pr.has_move_from_revision

    @property
    def is_move_to_revision(self) -> bool:
        return self._Paragraph__paragraph_break_run_pr.has_move_to_revision

    @property
    def is_start_of_cell(self) -> bool:
        parent = self.parent_node
        if parent is None:
            return False

        if nodeutil.is_markup_node(parent):
            # The node can be the first child of Sdt/CustomXml without being first in the cell.
            return self.is_in_cell and self.is_ancestor_node(self.first_non_markup_parent_node.first_child)

        return self.is_in_cell and self is parent.first_non_markup_composite_descendant

    @property
    def is_start_of_row(self) -> bool:
        return self.is_start_of_cell and self.parent_cell.is_first_cell

    @property
    def is_start_of_table(self) -> bool:
        return self.is_start_of_row and self.parent_row.is_first_row

    @property
    def node_type(self) -> NodeType:
        return NodeType.Paragraph

    @property
    def paragraph_break_character_style(self) -> Style:
        return self.document.styles.fetch_by_istd(
            self._Paragraph__paragraph_break_run_pr.istd,
            styleindex.DefaultParagraphFont)

    def reset_list_label(self, view: RevisionsView) -> None:
        if self._Paragraph__list_label is not None:
            self._Paragraph__list_label.set_label_string_and_value(None, None, None, view)