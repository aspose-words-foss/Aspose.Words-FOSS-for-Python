from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation.base import debug
from aspose.words_foss.model.text.controlchar import PageBreakChar
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.formatting.paraattr import ListId, ListLevel
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.nodes.nodeutil import is_markup_node
    from aspose.words_foss.model.document.revisionsview import RevisionsView
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    is_markup_node = _lazy_import(globals(), 'is_markup_node', 'aspose.words_foss.model.nodes.nodeutil', 'is_markup_node')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')

if TYPE_CHECKING:
    from aspose.words_foss.model.lists.listlabelutil import ListLabelUtil
    from aspose.words_foss.model.lists.listnumbergenerator import ListNumberGenerator
    from aspose.words_foss.model.lists.listnumberstate import ListNumberState
    from aspose.words_foss.model.text.paragraph import Paragraph


class ListLabelUtil_partial_part_1:
    @staticmethod
    def analyze_emptiness_and_page_breaks_in_paragraph(para: Paragraph) -> ListLabelUtil.ListLabelAction:
        from aspose.words_foss.model.lists.listlabelutil import ListLabelUtil

        result = ListLabelUtil.ListLabelAction.Undetermined

        for node in para:
            node_type = node.node_type
            if node_type in (
                NodeType.BookmarkStart,
                NodeType.BookmarkEnd,
                NodeType.EditableRangeStart,
                NodeType.EditableRangeEnd,
            ):
                # Skip bookmark nodes.
                # WORDSNET-25064 Skip editable range nodes as well.
                continue
            elif node_type == NodeType.Run:
                run_text = node.text
                if not stringutil.has_chars(run_text):
                    continue

                if ListLabelUtil.is_action_update_and_set(para) or ListLabelUtil.contains_non_page_break_chars(run_text):
                    return ListLabelUtil.ListLabelAction.UpdateAndSet

                result = ListLabelUtil.ListLabelAction.UpdateAndClear
            else:
                # A shape or something? The label is visible then.
                return ListLabelUtil.ListLabelAction.UpdateAndSet

        return result

    @staticmethod
    def build_list_label_fragments(state: ListNumberState, isArabicNumbersWithoutSeparators: bool) -> list[str]:
        from aspose.words_foss.model.lists.listlabelutil import ListLabelUtil

        build_level_label, _dummy = ListLabelUtil.build_level_label_fragments(
            state, state.get_list_level(), None, isArabicNumbersWithoutSeparators)
        return build_level_label

    @staticmethod
    def contains_non_page_break_chars(text: str) -> bool:
        for c in text:
            if c != PageBreakChar:
                return True

        return False

    @staticmethod
    def get_list_label_action(para: Paragraph, view: RevisionsView) -> ListLabelUtil.ListLabelAction:
        from aspose.words_foss.model.lists.listlabelutil import ListLabelUtil

        # If paragraph is marked for deletion it is not finally numbered.
        if view == RevisionsView.Final and para.is_delete_revision:
            return ListLabelUtil.ListLabelAction.Clear

        # If paragraph is marked for insertion it is not numbered originally.
        if view == RevisionsView.Original and para.is_insert_revision:
            return ListLabelUtil.ListLabelAction.Clear

        list_id = int(para.fetch_para_attr(ListId, view))
        if list_id == 0 or (para.is_in_cell and para.parent_cell.cell_pr.is_merged_to_previous):
            return ListLabelUtil.ListLabelAction.Clear

        result = ListLabelUtil.analyze_emptiness_and_page_breaks_in_paragraph(para)

        if result == ListLabelUtil.ListLabelAction.Undetermined:
            # Section breaks (breaks only, not the last paragraph in the document) seem to never update and display
            # list labels, unless they are in sdt (dd: customxml is probably also the case, so add generic markup check here
            # instead of just checking for sdt).
            if (not para.is_end_of_section) or para.is_end_of_document or is_markup_node(para.parent_node):
                result = ListLabelUtil.ListLabelAction.UpdateAndSet
            else:
                result = ListLabelUtil.ListLabelAction.Clear

        return result

    @staticmethod
    def is_action_update_and_set(para: Paragraph) -> bool:
        # andrnosk: WORDSNET-8481 If PageBreakChar is in cell we have to update and set its list label.
        if para.is_in_cell:
            return True

        # WORDSNET-13523 MS Word displays list label for PageBreakChar,
        # if following compatibility option is set.
        if para.document.doc_pr.CompatibilityOptions.split_pg_break_and_para_mark:
            return True

        return False

    @staticmethod
    def is_list_label_visible(para: Paragraph, view: RevisionsView) -> bool:
        from aspose.words_foss.model.lists.listlabelutil import ListLabelUtil

        list_label_action = ListLabelUtil.get_list_label_action(para, view)
        return (list_label_action != ListLabelUtil.ListLabelAction.UpdateAndClear) and (
            list_label_action != ListLabelUtil.ListLabelAction.Clear)

    @staticmethod
    def update_paragraph_list_label(para: Paragraph, generator: ListNumberGenerator, view: RevisionsView) -> bool:
        from aspose.words_foss.model.lists.listlabelutil import ListLabelUtil


        list_label_action = ListLabelUtil.get_list_label_action(para, view)

        original_list_id = int(para.fetch_para_attr(ListId, RevisionsView.Original))
        final_list_id = int(para.fetch_para_attr(ListId, RevisionsView.Final))

        list_id = original_list_id if view == RevisionsView.Original else final_list_id

        # WORDSNET-26889 Ignore numbering revision inherited from style format revision.
        if original_list_id != final_list_id and not para.para_pr.has_format_revision:
            list_id = final_list_id

        list_ = para.document.lists.get_list_by_list_id(list_id)
        # WORDSNET-13576 Do not number paragraphs referred to not existent list.
        if list_ is None:
            list_label_action = ListLabelUtil.ListLabelAction.Clear

        need_update = list_label_action != ListLabelUtil.ListLabelAction.Clear
        if need_update:
            list_level = int(para.fetch_para_attr(ListLevel, view))

            state = generator.get_next_list_number_state(list_, list_level)

            # WORDSNET-5554 Set LocaleId to be able to determine correct LocalizedOrdinalSuffix.
            state.locale_id = para.paragraph_break_font.locale_id

            if list_label_action == ListLabelUtil.ListLabelAction.UpdateAndSet:
                label_fragments = ListLabelUtil.build_list_label_fragments(state, False)
                label_arabic_numbers = ListLabelUtil.build_list_label_fragments(state, True)

                para.list_label.set_label_string_and_value(
                    label_fragments, label_arabic_numbers, state.snapshot(), view)

                # Update both labels at first pass.
                if view == RevisionsView.Original:
                    para.list_label.set_label_string_and_value(
                        label_fragments, label_arabic_numbers, state.snapshot(), RevisionsView.Final)

                return True

        para.reset_list_label(view)
        # Update both labels at first pass.
        if view == RevisionsView.Original:
            para.reset_list_label(RevisionsView.Final)

        return need_update