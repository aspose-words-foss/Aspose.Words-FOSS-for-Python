from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields import fieldutil
    from aspose.foundation.base.nullablebool import NullableBool
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fieldcode.fieldargument import FieldArgument
    from aspose.words_foss.model.fields.fieldseparatorpresence import FieldSeparatorPresence
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdatecleanupactions import FieldUpdateCleanupActions
    from aspose.words_foss.model.fields.update.fieldupdatecontextcontainer import FieldUpdateContextContainer
    from aspose.words_foss.model.fields.update.fieldupdatelistenerresponse import FieldUpdateListenerResponse
else:
    fieldutil = _lazy_import(globals(), 'fieldutil', 'aspose.words_foss.model.fields', 'fieldutil')
    NullableBool = _lazy_import(globals(), 'NullableBool', 'aspose.foundation.base.nullablebool', 'NullableBool')
    FieldSeparatorPresence = _lazy_import(globals(), 'FieldSeparatorPresence', 'aspose.words_foss.model.fields.fieldseparatorpresence', 'FieldSeparatorPresence')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    FieldUpdateCleanupActions = _lazy_import(globals(), 'FieldUpdateCleanupActions', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdatecleanupactions', 'FieldUpdateCleanupActions')
    FieldUpdateContextContainer = _lazy_import(globals(), 'FieldUpdateContextContainer', 'aspose.words_foss.model.fields.update.fieldupdatecontextcontainer', 'FieldUpdateContextContainer')
    FieldUpdateListenerResponse = _lazy_import(globals(), 'FieldUpdateListenerResponse', 'aspose.words_foss.model.fields.update.fieldupdatelistenerresponse', 'FieldUpdateListenerResponse')


class FieldUpdateContext_partial_part_1:
    def activate_child_context(self, childContext: 'FieldUpdateContext') -> None:
        from aspose.words_foss.model.fields.update.fieldupdatecontext import FieldUpdateContext

        childContext._FieldUpdateContext__parent_argument = FieldUpdateContext._FieldUpdateContext__pending_argument_placeholder
        if self.is_in_double_quotes:
            childContext.is_safe_replacing_possible = True

        # Make this context consider the specified child context's aggregate data as well.
        self.aggregate_child_context_data(childContext)

        # Remember the last activated child context so the next one could be inserted after it.
        self._FieldUpdateContext__last_activated_child_context = childContext

    @staticmethod
    def append_topmost_context(field: Field, updater: 'FieldUpdater', isTopmostField: NullableBool) -> 'FieldUpdateContext':
        from aspose.words_foss.model.fields.update.fieldupdatecontext import FieldUpdateContext

        context = FieldUpdateContext.insert_context(field, False, updater, None, True, isTopmostField)
        if context is not None:
            context.is_safe_replacing_possible = True

        return context

    @staticmethod
    def apply_remove_field_result_action_to_topmost_context(actions: FieldUpdateCleanupActions, topmostContextActions: FieldUpdateCleanupActions) -> bool:
        if (actions & FieldUpdateCleanupActions.RemoveFieldResult) == 0:
            return False

        return ((topmostContextActions & FieldUpdateCleanupActions.RemoveFieldResult)
                == FieldUpdateCleanupActions.RemoveFieldResult
                or topmostContextActions == FieldUpdateCleanupActions.None_)

    def bubble_remove_containing_paragraph_if_empty_action(self, actions: FieldUpdateCleanupActions) -> None:
        if (actions & FieldUpdateCleanupActions.RemoveContainingParagraphIfEmpty) == 0:
            return

        actions &= (FieldUpdateCleanupActions.RemoveFieldCode
                    | FieldUpdateCleanupActions.RemoveContainingParagraphIfEmpty
                    | FieldUpdateCleanupActions.RemoveContainingParagraphWithPunctuationMarks)

        if actions == FieldUpdateCleanupActions.None_:
            return

        for context in self.get_ancestral_cleanable_contexts():
            context.cleanup_actions |= actions

    def get_ancestral_cleanable_contexts(self) -> list['FieldUpdateContext']:
        result = []
        parent_context = self.parent_context
        while parent_context is not None and parent_context.is_cleanable:
            result.append(parent_context)
            parent_context = parent_context.parent_context
        return result

    def get_topmost_cleanable_context_or_self(self) -> 'FieldUpdateContext':
        topmost_cleanable_context = self
        while (topmost_cleanable_context.parent_context is not None
               and topmost_cleanable_context.parent_context.is_cleanable):
            topmost_cleanable_context = topmost_cleanable_context.parent_context
        return topmost_cleanable_context

    @staticmethod
    def get_updater(container: FieldUpdateContextContainer) -> 'FieldUpdater':
        from aspose.words_foss.model.fields.update.fieldupdatecontext import FieldUpdateContext

        while FieldUpdateContext.is_context(container):
            container = container.parent
        return container

    @staticmethod
    def insert_context(field: Field, isInFieldResult: bool, parent: FieldUpdateContextContainer, refChild: 'FieldUpdateContext', isAfter: bool, isTopmostField: NullableBool) -> 'FieldUpdateContext':
        from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater
        from aspose.words_foss.model.fields.update.fieldupdatecontext import FieldUpdateContext

        updater = FieldUpdateContext.get_updater(parent)
        parent_field = parent.field if FieldUpdateContext.is_context(parent) else None
        listener_response = updater.listeners.notify_updating(field, parent_field)

        if listener_response is not None:
            field = listener_response.field
        else:
            listener_response = FieldUpdateListenerResponse.Default

        context = FieldUpdateContext(
            field,
            isInFieldResult,
            listener_response,
            NullableBool.False_ if parent_field is not None else isTopmostField)

        FieldUpdateContextContainer.insert_child(parent, refChild, context, isAfter)
        context.register_cleanup_actions(listener_response.base_cleanup_actions)

        if not context.is_update_skipped:
            # The following call fills the field update tree downward recursively.
            context.field.begin_update(context)

            if updater.document.field_update_progress_context is not None:
                updater.document.field_update_progress_context.on_field_to_be_updated()

        if fieldutil.get_effective_field_locked(field):
            FieldUpdater.insert_field_result_fields_if_needed(context)

        return context

    def insert_field_result_context_after(self, field: Field) -> 'FieldUpdateContext':
        context = self.insert_context(field, True, self.parent, self, True, self._FieldUpdateContext__is_topmost_field)
        if context is None:
            return None

        context._FieldUpdateContext__parent_argument = self._FieldUpdateContext__parent_argument
        # This is because the field is contained in another field's result.
        context.is_safe_replacing_possible = True

        # Aggregate new context's data to all ancestor contexts.
        child_context = context
        parent_context = context.parent_context
        while parent_context is not None:
            parent_context.aggregate_child_context_data(child_context)
            child_context = parent_context
            parent_context = parent_context.parent_context

        return context

    def invalidate_field_code(self) -> None:
        self.field.invalidate_field_code_cache()
        self.field.parse_field_code()

        self.invalidate_parent_context_field_code()

    def invalidate_parent_context_field_code(self) -> None:
        if not self.has_parent_context:
            return

        self.parent_context.invalidate_field_code()

    @property
    def is_cleanable(self) -> bool:
        # Cleanup actions were forcibly set for the context, so its cleanability is overridden.
        if self.cleanup_actions != FieldUpdateCleanupActions.None_:
            return True

        # Fields without separator are not cleanable. MS Word does it in this way.
        if fieldutil.get_separator_presence(self.field.type_) == FieldSeparatorPresence.Never:
            return False

        # WORDSNET-27036 MS Word does not cleanup hyperlinks.
        if self.field.type_ == FieldType.FieldHyperlink:
            return False

        # Fields in header/footer containing child FCL fields are not cleaned up externally.
        return self.requires_immediate_update or not self.is_updated_by_layout_externally

    @property
    def is_topmost_cleanable_context(self) -> bool:
        return (self is self.get_topmost_cleanable_context_or_self()) and self.is_cleanable

    @property
    def is_updated_by_layout_externally(self) -> bool:
        return (self._FieldUpdateContext__has_any_value_provided_by_layout
                and self.field.is_in_header_footer
                and not self.updater.is_update_initiated_by_layout)

    def notify_argument_added(self, argument: FieldArgument) -> None:
        from aspose.words_foss.model.fields.update.fieldupdatecontext import FieldUpdateContext

        if not self.has_children:
            return

        # Replace pending argument placeholders with the real argument for all child contexts.
        for child_context in self:
            if child_context._FieldUpdateContext__parent_argument is FieldUpdateContext._FieldUpdateContext__pending_argument_placeholder:
                child_context._FieldUpdateContext__parent_argument = argument

    def notify_cleanup_performed(self) -> None:
        # Cleanup is performed only once per context, so cleanup actions are reset after it.
        self.cleanup_actions = FieldUpdateCleanupActions.None_

    def notify_field_code_parsed(self) -> None:
        from aspose.words_foss.model.fields.update.fieldupdatecontext import FieldUpdateContext

        # Reset the last activated child context.
        self._FieldUpdateContext__last_activated_child_context = None

        if self.has_children:
            # Iterate over a copy, because inactive children are removed here.
            for child_context in list(self):
                if child_context._FieldUpdateContext__parent_argument is FieldUpdateContext._FieldUpdateContext__pending_argument_placeholder:
                    child_context._FieldUpdateContext__parent_argument = FieldUpdateContext.UnknownFieldArgument(self.field)

                # Inactive children left over from the parent field code are removed here.
                if child_context._FieldUpdateContext__parent_argument is None:
                    FieldUpdateContextContainer.remove_child(child_context)

        # If the context is being added to a field update tree, its aggregate data is calculated automatically.
        # In other cases we should manually recalculate aggregate data for all ancestor contexts.
        if not self.updater.is_field_to_update_inserting:
            parent_context = self.parent_context
            while parent_context is not None:
                parent_context.recalc_aggregate_data()
                parent_context = parent_context.parent_context

    def notify_field_code_parsing(self) -> None:
        # We should recalculate aggregate data, so reset it here.
        self.reset_aggregate_data()

        # Deactivate children: they are unbound from their parent field arguments until the code is parsed.
        if self.has_children:
            for child_context in self:
                child_context._FieldUpdateContext__parent_argument = None
                child_context.is_safe_replacing_possible = child_context.is_in_field_result

    def notify_update_progress_current_field_is_updated(self) -> None:
        if self._FieldUpdateContext__is_update_progress_notified:
            return

        if not self.field.is_updating:
            return

        progress_context = self.updater.document.field_update_progress_context
        if progress_context is None:
            return

        progress_context.on_field_updated()
        progress_context.notify_internal()

        self._FieldUpdateContext__is_update_progress_notified = True

    def recalc_aggregate_data(self) -> None:
        self.reset_aggregate_data()

        if self.has_children:
            for child_context in self:
                self.aggregate_child_context_data(child_context)

    def register_cleanup_actions(self, actions: FieldUpdateCleanupActions) -> None:
        self.cleanup_actions |= actions

        if ((actions & FieldUpdateCleanupActions.RemoveContainingFieldCode) == 0) or not self.has_parent_context:
            # If the cleanup actions do not affect parent field code, simply apply them as is.
            return

        self.cleanup_actions |= (actions & FieldUpdateCleanupActions.RemoveFieldResult)

        # Rearrange cleanup actions to apply them to the topmost cleanable context.
        actions ^= FieldUpdateCleanupActions.RemoveContainingFieldCode
        actions |= FieldUpdateCleanupActions.RemoveFieldCode

        topmost_cleanable_context = self.get_topmost_cleanable_context_or_self()

        apply_result_action = self.apply_remove_field_result_action_to_topmost_context(actions, topmost_cleanable_context.cleanup_actions)

        topmost_cleanable_context.cleanup_actions |= actions
        # WORDSNET-11549 Apply RemoveFieldResult action only if requested by all nested cleanable contexts.
        if not apply_result_action:
            topmost_cleanable_context.cleanup_actions &= ~FieldUpdateCleanupActions.RemoveFieldResult

        # WORDSNET-23511 Apply RemoveContainingParagraphIfEmpty action to all parent contexts.
        self.bubble_remove_containing_paragraph_if_empty_action(actions)

    @property
    def updater(self) -> 'FieldUpdater':
        return self.get_updater(self.parent)