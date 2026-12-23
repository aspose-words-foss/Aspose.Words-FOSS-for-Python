from __future__ import annotations

import contextlib
from typing import TYPE_CHECKING, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields import fieldutil
    from aspose.foundation.base.nullablebool import NullableBool
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.fields.fieldchildupdatestage import FieldChildUpdateStage
    from aspose.words_foss.model.fields.update.fieldupdatecontext import FieldUpdateContext
    from aspose.words_foss.model.fields.update.fieldupdateresults import FieldUpdateResults
    from aspose.words_foss.model.fields.update.fieldupdatestage import FieldUpdateStage
    from aspose.words_foss.model.fields.update.fieldupdatestrategy import FieldUpdateStrategy
else:
    fieldutil = _lazy_import(globals(), 'fieldutil', 'aspose.words_foss.model.fields', 'fieldutil')
    NullableBool = _lazy_import(globals(), 'NullableBool', 'aspose.foundation.base.nullablebool', 'NullableBool')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    FieldChildUpdateStage = _lazy_import(globals(), 'FieldChildUpdateStage', 'aspose.words_foss.model.fields.fieldchildupdatestage', 'FieldChildUpdateStage')
    FieldUpdateContext = _lazy_import(globals(), 'FieldUpdateContext', 'aspose.words_foss.model.fields.update.fieldupdatecontext', 'FieldUpdateContext')
    FieldUpdateResults = _lazy_import(globals(), 'FieldUpdateResults', 'aspose.words_foss.model.fields.update.fieldupdateresults', 'FieldUpdateResults')
    FieldUpdateStage = _lazy_import(globals(), 'FieldUpdateStage', 'aspose.words_foss.model.fields.update.fieldupdatestage', 'FieldUpdateStage')
    FieldUpdateStrategy = _lazy_import(globals(), 'FieldUpdateStrategy', 'aspose.words_foss.model.fields.update.fieldupdatestrategy', 'FieldUpdateStrategy')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fielddisplaycontext import FieldDisplayContext
    from aspose.words_foss.model.fields.update.fieldupdatecontextcontainer import FieldUpdateContextContainer
    from aspose.words_foss.model.fields.update.externalaction.iexternalaction import IExternalAction


class FieldUpdater_partial_part_3:
    @property
    def current_stage(self) -> FieldUpdateStage:
        return self._FieldUpdater__current_stage

    @current_stage.setter
    def current_stage(self, value: FieldUpdateStage) -> None:
        self._FieldUpdater__current_stage = value

    def finalize_update_fields_on_current_stage(self, container: FieldUpdateContextContainer) -> bool:
        # The parent field code cache may have been invalidated by a child field's update. In that case
        # it is reparsed here and the children's update continues; fields already updated are skipped
        # by is_update_performed.
        #
        # If the container is the updater, it does not correspond to any field in a document.
        if container is self:
            return True

        # If the container is a context whose field has a valid field code cache, the update is finalized.
        context = container
        if context.field.has_field_code_cache:
            return True

        # The parent field code cache is invalid: reparse it and continue the children's update.
        context.field.parse_field_code()
        return False

    @staticmethod
    def get_field_update_strategy_by_ancestor(context: FieldUpdateContext) -> FieldUpdateStrategy:
        child_context = context
        parent_context = context.parent_context
        while parent_context is not None:
            if parent_context.field.supports_conditional_update:
                parent_context.field.ensure_field_code_cache()
                strategy = parent_context.field.get_child_fields_update_strategy_in_argument(
                    child_context.parent_argument
                )
                if strategy != FieldUpdateStrategy.Update:
                    return strategy

            child_context = parent_context
            parent_context = parent_context.parent_context

        return FieldUpdateStrategy.Update

    def get_update_strategy_on_current_stage(self, context: FieldUpdateContext) -> FieldUpdateStrategy:
        from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater

        # The order of the following checks is very important. Do not change it, unless you really
        # understand what you are doing.

        if fieldutil.get_effective_field_locked(context.field):
            return FieldUpdateStrategy.Defer

        if self._FieldUpdater__is_update_dirty_fields and not context.field.is_dirty:
            return FieldUpdateStrategy.Defer

        strategy_by_ancestor = FieldUpdater.get_field_update_strategy_by_ancestor(context)

        # 0. The field's update can be rejected by its ancestor field.
        if not context.requires_immediate_update and (
            strategy_by_ancestor == FieldUpdateStrategy.Reject or strategy_by_ancestor == FieldUpdateStrategy.Skip
        ):
            return strategy_by_ancestor

        # 1. If the field update is deferred to a later stage, skip it.
        if context.stage_to_defer > self.current_stage:
            return FieldUpdateStrategy.Skip

        # 2. If the field requires an immediate update, do it right away.
        if context.requires_immediate_update:
            return FieldUpdateStrategy.Update

        # 3. If a common field should be updated externally by the layout, skip it.
        if context.is_updated_by_layout_externally:
            return FieldUpdateStrategy.Skip

        # 4. Skip update, if any child fields update skipped.
        if FieldUpdater.is_any_child_fields_update_skipped(context):
            return FieldUpdateStrategy.Skip

        # 5. The field's update can be deferred by its ancestor field.
        if strategy_by_ancestor == FieldUpdateStrategy.Defer:
            return FieldUpdateStrategy.Defer

        # 6. Common fields should be updated after all of its children.
        if not context.are_all_child_fields_updated:
            return FieldUpdateStrategy.Skip

        return FieldUpdateStrategy.Update

    @staticmethod
    def is_any_child_fields_update_skipped(context: FieldUpdateContext) -> bool:
        from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater

        # Return if all child fields are updated.
        if context.are_all_child_fields_updated:
            return False

        for child_context in context:
            if child_context.field_update_strategy == FieldUpdateStrategy.Skip:
                return True

            if FieldUpdater.is_any_child_fields_update_skipped(child_context):
                return True

        return False

    def notify_layout_field_result_changed(
        self, context: FieldUpdateContext, updateResults: FieldUpdateResults
    ) -> None:
        # FOSS
        pass

    @overload
    def request_external_action(self, action: IExternalAction, /) -> None: ...
    @overload
    def request_external_action(self, action: IExternalAction, stage: FieldUpdateStage, /) -> None: ...
    def request_external_action(self, action: IExternalAction, stage: FieldUpdateStage = ..., /) -> None:
        if stage is ...:
            stage = self.current_stage
        if self.external_actions.add(stage, action) and stage == self.current_stage:
            action.perform()

    def update_child_fields_on_current_stage(self, context: FieldUpdateContext) -> None:
        from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater

        if context.are_all_child_fields_updated:
            return

        is_update_deferred = FieldUpdater.get_field_update_strategy_by_ancestor(context) != FieldUpdateStrategy.Update

        # Update child fields by stages, if it is required. If the field's update is deferred, its child
        # fields are not updated by stages, because only immediate child fields are updated in that case.
        if not is_update_deferred and context.field.supports_conditional_update:
            context.child_update_stage = FieldChildUpdateStage.Permanent
            self.update_fields_on_current_stage(context)
            context.child_update_stage = FieldChildUpdateStage.Conditional

        if not self.update_fields_on_current_stage(context):
            return

        # If the field's update is deferred, its child fields' update is deferred too, so they are not
        # considered as updated in this case.
        if not is_update_deferred:
            context.notify_all_child_fields_updated()

    @overload
    @staticmethod
    def update_field(field: Field, /) -> None: ...
    @overload
    @staticmethod
    def update_field(self, context: FieldUpdateContext, /) -> None: ...
    @overload
    @staticmethod
    def update_field(field: Field, displayContext: FieldDisplayContext, isTopmostField: NullableBool, /) -> FieldUpdateResults: ...
    @staticmethod
    def update_field(
        field: Field | FieldUpdateContext,
        displayContext: FieldDisplayContext = ...,
        isTopmostField: NullableBool = ...,
        /,
    ) -> None | FieldUpdateResults:
        from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater

        if isinstance(field, FieldUpdateContext):
            # The instance overload, UpdateField(context): its updater is the context's own.
            context = field
            updater = context.updater

            # Request the field's update through layout ...
            if updater.need_request_update_field_by_layout(context) and updater.display_context.update_field(
                context.field, context.is_topmost_field
            ):
                updater.reflow_layout_or_defer(context.field)
                return None

            # ... if it is rejected, update the field in a common way.
            results = FieldUpdater.update_field_core(context)
            updater.notify_layout_field_result_changed(context, results)
            return None

        if displayContext is ... and isTopmostField is ...:
            # The static overload, UpdateField(field): a full cycle without a display context.
            FieldUpdater.update_field_full_cycle(field, None, NullableBool.NotDefined)
            return None

        # Ensure display context, it can not be null at this point.

        # Only fields located in header/footer can be updated in a full cycle at this point.

        if not field.is_updating:
            return FieldUpdater.update_field_full_cycle(field, displayContext, isTopmostField)

        # If the field is being updated already, the same display context should be passed during its
        # roundtrip.

        return FieldUpdater.update_field_core(field.update_context)

    @staticmethod
    def update_field_full_cycle(
        field: Field, displayContext: FieldDisplayContext, isTopmostField: NullableBool
    ) -> FieldUpdateResults:
        from aspose.words_foss.model.fields.update.fieldupdater import FieldUpdater

        # The field should not be updated already.

        updater = FieldUpdater(field.fetch_document(), displayContext)
        updater.ensure_field_update_progress_context()
        context = updater.add_topmost_field_to_update(field, isTopmostField)
        with (context if context is not None else contextlib.nullcontext()):
            if context is None:
                updater.release_field_update_progress_context()
                return FieldUpdateResults.None_

            updater.update_fields_by_stages(FieldUpdateStage.MainLoop, FieldUpdateStage.DeferredUpdateLayout)
            updater.finalize_update_fields()

            return context.update_results

    def update_field_on_current_stage(self, context: FieldUpdateContext) -> bool:
        updater = context.updater
        strategy = self.get_update_strategy_on_current_stage(context)

        # Cache strategy to use during parent context update strategy calculating.
        context.field_update_strategy = strategy

        try:
            if strategy == FieldUpdateStrategy.Update:
                self.update_field(context)
            elif strategy == FieldUpdateStrategy.Skip:
                return False
            elif strategy == FieldUpdateStrategy.Defer or strategy == FieldUpdateStrategy.Reject:
                context.notify_update_progress_current_field_is_updated()
            else:
                raise ArgumentOutOfRangeException()
        finally:
            updater.listeners.notify_updated(context, strategy)

        return True

    def update_fields_by_stages(self, startStage: FieldUpdateStage, endStage: FieldUpdateStage) -> None:
        for stage in range(int(startStage), int(endStage) + 1):
            self.current_stage = FieldUpdateStage(stage)
            self.external_actions.perform(self.current_stage)
            self.update_fields_on_current_stage(self)

    def update_fields_on_current_stage(self, container: FieldUpdateContextContainer) -> bool:
        if not container.has_children:
            return True

        while True:
            result = True

            for context in container:
                # If the field's update is skipped or the field is updated already, move to the next one.
                if context.is_update_skipped or context.is_update_performed:
                    continue

                # Update child fields first and the field itself then.
                self.update_child_fields_on_current_stage(context)
                if not self.update_field_on_current_stage(context):
                    result = False

            if self.finalize_update_fields_on_current_stage(container):
                break

        return result