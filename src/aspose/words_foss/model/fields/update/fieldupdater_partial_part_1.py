from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields import fieldutil
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.document import wordutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.fields.update.fieldresultbookmarspreserver import FieldResultBookmarsPreserver
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdatecleanupactions import FieldUpdateCleanupActions
else:
    fieldutil = _lazy_import(globals(), 'fieldutil', 'aspose.words_foss.model.fields', 'fieldutil')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    wordutil = _lazy_import(globals(), 'wordutil', 'aspose.words_foss.model.document', 'wordutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    FieldResultBookmarsPreserver = _lazy_import(globals(), 'FieldResultBookmarsPreserver', 'aspose.words_foss.model.fields.update.fieldresultbookmarspreserver', 'FieldResultBookmarsPreserver')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')
    FieldUpdateCleanupActions = _lazy_import(globals(), 'FieldUpdateCleanupActions', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdatecleanupactions', 'FieldUpdateCleanupActions')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater
    from aspose.words_foss.model.fields.update.fieldupdatecontext import FieldUpdateContext
    from aspose.words_foss.model.text.paragraph import Paragraph


class FieldUpdater_partial_part_1:
    def finalize_update_fields(self) -> None:
        self._FieldUpdater__toc_entries_bookmark_deferred_remover.remove_frozen_bookmarks()
        self._FieldUpdater__field_cleaner.finalize_cleanup()
        self.remove_deferred_fields()
        self.clear_bookmark_cache()
        self.reflow_layout_if_needed()
        self.notify_update_progress_children_fields_are_updated()
        self.release_field_update_progress_context()

    @staticmethod
    def is_cleanable_paragraph(paragraph: Paragraph, context: FieldUpdateContext) -> bool:
        punctuation_marks_allowed = (
            context.cleanup_actions & FieldUpdateCleanupActions.RemoveContainingParagraphWithPunctuationMarks
        ) != 0
        child_node = paragraph.first_child
        while child_node is not None:
            if nodeutil.is_whitespace(child_node):
                child_node = child_node.next_sibling
                continue

            if not punctuation_marks_allowed:
                return False

            if child_node.node_type != NodeType.Run:
                return False

            child_text = child_node.get_text()
            for c in child_text:
                if c.isspace():
                    continue

                if stringutil.is_punctuation_mark(c):
                    continue

                return False

            child_node = child_node.next_sibling

        return True

    @staticmethod
    def is_updated_with_layout_in_header_footer(context: FieldUpdateContext) -> bool:
        if fieldutil.is_updated_with_layout_in_header_footer(context.field.type_):
            return True

        if context.has_children:
            for child_context in context:
                if FieldUpdater_partial_part_1.is_updated_with_layout_in_header_footer(child_context):
                    return True

        return False

    @staticmethod
    def need_remove_empty_paragraph(paragraph: Paragraph, context: FieldUpdateContext) -> bool:
        if paragraph is None:
            return False

        if (context.cleanup_actions & FieldUpdateCleanupActions.RemoveContainingParagraphIfEmpty) == 0:
            return False

        if not FieldUpdater_partial_part_1.is_cleanable_paragraph(paragraph, context):
            return False

        if not wordutil.paragraph_can_be_removed(paragraph):
            return False

        return True

    @staticmethod
    def perform_cleanup(context: FieldUpdateContext, fieldUpdater: FieldUpdater) -> None:
        # Retrieve paragraph before replace field with its result.
        containing_paragraph = (
            context.field.start.parent_paragraph
            if context.field.start.parent_paragraph is context.field.end.parent_paragraph
            else None
        )

        remove_field_code_performed = FieldUpdater_partial_part_1.perform_remove_field_code(context, fieldUpdater)

        if FieldUpdater_partial_part_1.need_remove_empty_paragraph(containing_paragraph, context):
            if fieldUpdater._FieldUpdater__field_cleaner.remove_empty_paragraph(containing_paragraph):
                context.invalidate_parent_context_field_code()

        if remove_field_code_performed:
            context.notify_cleanup_performed()

    @staticmethod
    def perform_postponed_remove_field_code(context: FieldUpdateContext, fieldUpdater: FieldUpdater) -> bool:
        if FieldUpdater_partial_part_1.remove_field_code(context, fieldUpdater):
            return True

        if context.has_children:
            for child_context in context:
                FieldUpdater_partial_part_1.perform_postponed_remove_field_code(child_context, fieldUpdater)

        return False

    @staticmethod
    def perform_remove_field_code(context: FieldUpdateContext, fieldUpdater: FieldUpdater) -> bool:
        if context.is_topmost_cleanable_context:
            return FieldUpdater_partial_part_1.perform_postponed_remove_field_code(context, fieldUpdater)

        # WORDSNET-12486 Perform field code removing only for field with empty result. Otherwise we need invalidate parent field code.
        # But it makes mail merge extremely slow.
        if (context.field.result == "") and FieldUpdater_partial_part_1.remove_field_code(context, fieldUpdater):
            return True

        return False

    @staticmethod
    def raise_field_updated_event(field: Field, updater: FieldUpdater) -> None:
        callback = updater.document.field_options.field_updating_callback
        if callback is None:
            return

        callback.field_updated(field)

    @staticmethod
    def raise_field_updating_event(field: Field, updater: FieldUpdater) -> None:
        callback = updater.document.field_options.field_updating_callback
        if callback is None:
            return

        callback.field_updating(field)

    def reflow_layout(self) -> None:
        # FOSS
        self._FieldUpdater__need_reflow_layout = False

    def reflow_layout_if_needed(self) -> None:
        if not self._FieldUpdater__need_reflow_layout:
            return

        self.reflow_layout()

    @staticmethod
    def release_context_references(context: FieldUpdateContext) -> None:
        if context.has_children:
            for child_context in context:
                FieldUpdater_partial_part_1.release_context_references(child_context)

        if not context.is_update_skipped:
            context.field.end_update()

    def release_field_update_progress_context(self) -> None:
        if self.document.field_update_progress_context.owner is not self:
            return

        self.document.field_update_progress_context.on_update_completed()
        self.document.field_update_progress_context = None

    def remove_deferred_fields(self) -> None:
        if not self._FieldUpdater__deferred_fields_to_remove:
            return

        for field in self._FieldUpdater__deferred_fields_to_remove:
            field.remove()

        self._FieldUpdater__deferred_fields_to_remove.clear()

    @staticmethod
    def remove_field_code(context: FieldUpdateContext, fieldUpdater: FieldUpdater) -> bool:
        if (context.cleanup_actions & FieldUpdateCleanupActions.RemoveFieldCode) != 0:
            return fieldUpdater._FieldUpdater__field_cleaner.remove_field_code(context)

        return False

    @staticmethod
    def requires_immediate_reflow_layout(field: Field) -> bool:
        if field.type_ != FieldType.FieldIndex:
            return False

        result = field.get_field_result_range()
        for node in result:
            if node.node_type == NodeType.Section:
                return True

        return False

    @staticmethod
    def update_field_using_current_culture(field: Field) -> bool:
        # WORDSNET-10517, WORDSNET-21236 MS Word keeps bookmark nodes within field result during field update.
        bookmarks_preserver = FieldResultBookmarsPreserver(field)

        bookmark_deferred_remover = field.updater._FieldUpdater__toc_entries_bookmark_deferred_remover
        bookmark_deferred_remover.freeze_bookmarks(field)

        action = (
            FieldUpdateActionInsertErrorMessage(field, field.field_code_cache.parse_error_message)
            if field.field_code_cache.has_parse_error
            else field.update_core()
        )

        # If the field result's removal is required, we should not postpone it, since the field result
        # affects the parent field's code and hence its result either. Moreover, it does not make any
        # sense to update the field result in this case.
        #
        # Other cleanup actions can be safely postponed to reduce parent field code reparsings.
        #
        if (field.update_context.cleanup_actions & FieldUpdateCleanupActions.RemoveFieldResult) != 0:
            # If the field does not have any result, do nothing.
            if (not field.has_separator) or (field.separator.next_sibling is field.end):
                return False

            field.remove_field_result()
            return True

        if action is None:
            return False

        action.perform()

        # WORDSNET-10517, WORDSNET-21236 MS Word keeps bookmark nodes within field result during field update.
        bookmarks_preserver.restore()

        # WORDSNET-13586 Restore bookmarks in field result used by PAGEREF fields in TOC entries which update is deferred.
        bookmark_deferred_remover.restore_frozen_bookmarks(field)

        field.is_dirty = False

        return True