from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields import fieldutil
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
else:
    fieldutil = _lazy_import(globals(), 'fieldutil', 'aspose.words_foss.model.fields', 'fieldutil')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart


class FieldUpdateContext_partial_part_2:
    def notify_child_field_encountered(self, start: 'FieldStart', separator: FieldSeparator, end: FieldEnd) -> None:

        if not self.try_activate_inactive_child_context(start):
            self.try_activate_new_child_context(start, separator, end)

    def try_activate_inactive_child_context(self, start: 'FieldStart') -> bool:
        from aspose.words_foss.model.fields.update.fieldupdatecontext import FieldUpdateContext

        # If the context does not have any children or it is being inserted to a field update tree, it definitely
        # does not contain inactive children.
        if not self.has_children or self.updater.is_field_to_update_inserting:
            return False

        stage = (FieldUpdateContext.ChildContextActivationStage.Search
                 if self._FieldUpdateContext__last_activated_child_context is None
                 else FieldUpdateContext.ChildContextActivationStage.InitSearch)

        for child_context in self:
            if stage == FieldUpdateContext.ChildContextActivationStage.InitSearch:
                # Child contexts before the last encountered one are not considered, since their order matters.
                if child_context is self._FieldUpdateContext__last_activated_child_context:
                    stage = FieldUpdateContext.ChildContextActivationStage.Search
            elif stage == FieldUpdateContext.ChildContextActivationStage.Search:
                if child_context.field.start is start:
                    # Corresponding inactive child context is found. Activate it.
                    self.activate_child_context(child_context)

                    # If the field requires fields in its result to be updated, search and activate
                    # their contexts either.
                    if not fieldutil.requires_update_fields_in_result(child_context.field.type_):
                        return True

                    stage = FieldUpdateContext.ChildContextActivationStage.ActivateDependants
            elif stage == FieldUpdateContext.ChildContextActivationStage.ActivateDependants:
                # Quit on the first independent child context encountered.
                if not child_context.is_in_field_result:
                    return True

                self.activate_child_context(child_context)
            else:
                raise ArgumentOutOfRangeException()

        # If we have stopped while activating dependent child contexts, then the activation succeeded.
        # Otherwise, corresponding inactive child context was not found.
        return stage == FieldUpdateContext.ChildContextActivationStage.ActivateDependants

    def try_activate_new_child_context(self, start: 'FieldStart', separator: FieldSeparator, end: FieldEnd) -> None:
        from aspose.words_foss.model.fields import fieldfactory
        from aspose.words_foss.model.fields.update.fieldupdatecontext import FieldUpdateContext

        child_field = fieldfactory.create_field(start, separator, end)

        # If we have encountered any child context we should add new child context after the last encountered one.
        # Otherwise, we should prepend new child context, since this context can contain inactive children.
        is_after = self._FieldUpdateContext__last_activated_child_context is not None

        child_context = FieldUpdateContext.insert_context(
            child_field,
            False,
            self,
            self._FieldUpdateContext__last_activated_child_context,
            is_after,
            self._FieldUpdateContext__is_topmost_field,
        )
        if child_context is None:
            return

        self.activate_child_context(child_context)