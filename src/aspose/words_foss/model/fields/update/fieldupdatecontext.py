from __future__ import annotations
from aspose.words_foss.model.fields.update.fieldupdatecontext_partial_part_1 import FieldUpdateContext_partial_part_1
from aspose.words_foss.model.fields.update.fieldupdatecontext_partial_part_2 import FieldUpdateContext_partial_part_2

from enum import IntEnum
from typing import Any

from aspose.words_foss.model.fields.update.fieldupdatecontextcontainer import FieldUpdateContextContainer
from aspose.words_foss.model.fields.fieldcode.ifieldargument import IFieldArgument
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.fields import fieldutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.base.nullablebool import NullableBool
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fieldarea import FieldArea
    from aspose.words_foss.model.fields.fieldchildupdatestage import FieldChildUpdateStage
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdatecleanupactions import FieldUpdateCleanupActions
    from aspose.words_foss.model.fields.update.fieldupdatelistenerresponse import FieldUpdateListenerResponse
    from aspose.words_foss.model.fields.update.fieldupdatepreferredstagestrategy import FieldUpdatePreferredStageStrategy
    from aspose.words_foss.model.fields.update.fieldupdateresults import FieldUpdateResults
    from aspose.words_foss.model.fields.update.fieldupdatestage import FieldUpdateStage
    from aspose.words_foss.model.fields.update.fieldupdatestrategy import FieldUpdateStrategy
    from aspose.words_foss.model.nodes.manipulation.noderemover import NodeRemover
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    fieldutil = _lazy_import(globals(), 'fieldutil', 'aspose.words_foss.model.fields', 'fieldutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    NullableBool = _lazy_import(globals(), 'NullableBool', 'aspose.foundation.base.nullablebool', 'NullableBool')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    FieldArea = _lazy_import(globals(), 'FieldArea', 'aspose.words_foss.model.fields.fieldarea', 'FieldArea')
    FieldChildUpdateStage = _lazy_import(globals(), 'FieldChildUpdateStage', 'aspose.words_foss.model.fields.fieldchildupdatestage', 'FieldChildUpdateStage')
    FieldUpdateCleanupActions = _lazy_import(globals(), 'FieldUpdateCleanupActions', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdatecleanupactions', 'FieldUpdateCleanupActions')
    FieldUpdatePreferredStageStrategy = _lazy_import(globals(), 'FieldUpdatePreferredStageStrategy', 'aspose.words_foss.model.fields.update.fieldupdatepreferredstagestrategy', 'FieldUpdatePreferredStageStrategy')
    FieldUpdateResults = _lazy_import(globals(), 'FieldUpdateResults', 'aspose.words_foss.model.fields.update.fieldupdateresults', 'FieldUpdateResults')
    FieldUpdateStage = _lazy_import(globals(), 'FieldUpdateStage', 'aspose.words_foss.model.fields.update.fieldupdatestage', 'FieldUpdateStage')
    FieldUpdateStrategy = _lazy_import(globals(), 'FieldUpdateStrategy', 'aspose.words_foss.model.fields.update.fieldupdatestrategy', 'FieldUpdateStrategy')
    NodeRemover = _lazy_import(globals(), 'NodeRemover', 'aspose.words_foss.model.nodes.manipulation.noderemover', 'NodeRemover')


class FieldUpdateContext(FieldUpdateContext_partial_part_1, FieldUpdateContext_partial_part_2, FieldUpdateContextContainer):

    class ChildContextActivationStage(IntEnum):
        InitSearch = 0
        Search = 1
        ActivateDependants = 2

        @classmethod
        def _missing_(cls, value):
            if not isinstance(value, int):
                return None
            member = int.__new__(cls, value)
            member._name_ = str(value)
            member._value_ = value
            return member

    __pending_argument_placeholder: object = object()

    class FieldOldResultNodesCombiner:
        def __init__(self, fieldUpdateContext: FieldUpdateContext) -> None:
            self.__field_update_context = fieldUpdateContext

        def dispose(self) -> None:
            self.__field_update_context.join_old_result_nodes()

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            self.dispose()

    class UnknownFieldArgument(IFieldArgument):
        def __init__(self, field: Field) -> None:
            self.__field = field

        def invalidate_text(self) -> None:
            # The field's argument text may be carried by its field code cache, so the whole
            # cache is invalidated and refreshed on request.
            self.__field.invalidate_field_code_cache()

    def __init__(self, field: Field, isInFieldResult: bool, listenerResponse: FieldUpdateListenerResponse, isTopmostField: NullableBool) -> None:
        super().__init__()
        self.__are_all_child_fields_updated = False
        self.__child_update_stage = FieldChildUpdateStage(0)
        self.__field_update_strategy = FieldUpdateStrategy(0)
        self.__has_any_value_provided_by_layout = False
        self.__is_in_double_quotes = False
        self.__is_safe_replacing_possible = False
        self.__is_update_performed = False
        self.__is_update_progress_notified = False
        self.__is_update_skipped = False
        self.__last_activated_child_context = None
        self.__old_result_remover = None
        self.__parent_argument = None
        self.__stage_to_defer = FieldUpdateStage(0)

        self.__cleanup_actions = FieldUpdateCleanupActions.None_
        self.__update_results = FieldUpdateResults.None_

        self.__field = field
        self.__is_in_field_result = isInFieldResult
        self.__requires_immediate_update = listenerResponse.requires_immediate_update
        self.__is_topmost_field = isTopmostField
        self.__is_auto_updatable_before_save = NullableBool.NotDefined

        strategy = listenerResponse.preferred_stage_strategy
        if strategy == FieldUpdatePreferredStageStrategy.MainLoop:
            self.__stage_to_defer = FieldUpdateStage.MainLoop
        elif strategy == FieldUpdatePreferredStageStrategy.Skip:
            # WORDSNET-9610: the context of a field whose update a listener rejected is kept in the
            # field update tree, so that a nested region does not capture an outer field. The update
            # of the field is skipped.
            self.__is_update_skipped = True
        else:
            raise ArgumentOutOfRangeException()

    def __str__(self) -> str:
        return self.to_string()

    def aggregate_child_context_data(self, childContext: FieldUpdateContext) -> None:
        if childContext.__has_any_value_provided_by_layout:
            self.__has_any_value_provided_by_layout = True

    @property
    def are_all_child_fields_updated(self) -> bool:
        return self.__are_all_child_fields_updated

    @are_all_child_fields_updated.setter
    def are_all_child_fields_updated(self, value: bool) -> None:
        self.__are_all_child_fields_updated = value

    @property
    def child_update_stage(self) -> FieldChildUpdateStage:
        return self.__child_update_stage

    @child_update_stage.setter
    def child_update_stage(self, value: FieldChildUpdateStage) -> None:
        self.__child_update_stage = value

    @property
    def cleanup_actions(self) -> FieldUpdateCleanupActions:
        return self.__cleanup_actions

    @cleanup_actions.setter
    def cleanup_actions(self, value: FieldUpdateCleanupActions) -> None:
        self.__cleanup_actions = value

    def close_resources(self) -> None:
        if self.__old_result_remover is not None:
            self.__old_result_remover.dispose()
            self.__old_result_remover = None

    def dispose(self) -> None:
        self.close_resources()

    @property
    def field(self) -> Field:
        return self.__field

    @property
    def field_update_strategy(self) -> FieldUpdateStrategy:
        return self.__field_update_strategy

    @field_update_strategy.setter
    def field_update_strategy(self, value: FieldUpdateStrategy) -> None:
        self.__field_update_strategy = value

    @property
    def has_parent_context(self) -> bool:
        return self.parent is not None and self.is_context(self.parent)

    @property
    def is_auto_updatable_before_save(self) -> NullableBool:
        return self.__is_auto_updatable_before_save

    @is_auto_updatable_before_save.setter
    def is_auto_updatable_before_save(self, value: NullableBool) -> None:
        self.__is_auto_updatable_before_save = value

    @staticmethod
    def is_context(container: FieldUpdateContextContainer) -> bool:
        return container.parent is not None

    @property
    def is_in_double_quotes(self) -> bool:
        return self.__is_in_double_quotes

    @is_in_double_quotes.setter
    def is_in_double_quotes(self, value: bool) -> None:
        self.__is_in_double_quotes = value

    @property
    def is_in_field_result(self) -> bool:
        return self.__is_in_field_result

    @property
    def is_safe_replacing_possible(self) -> bool:
        return self.__is_safe_replacing_possible

    @is_safe_replacing_possible.setter
    def is_safe_replacing_possible(self, value: bool) -> None:
        self.__is_safe_replacing_possible = value

    @property
    def is_topmost_field(self) -> bool:
        if self.has_parent_context:
            return False

        if self.__is_topmost_field == NullableBool.NotDefined:
            self.__is_topmost_field = (NullableBool.True_
                                       if self.field.is_topmost_field()
                                       else NullableBool.False_)

        return self.__is_topmost_field == NullableBool.True_

    @property
    def is_update_performed(self) -> bool:
        return self.__is_update_performed

    @is_update_performed.setter
    def is_update_performed(self, value: bool) -> None:
        self.__is_update_performed = value

    @property
    def is_update_skipped(self) -> bool:
        return self.__is_update_skipped

    def join_old_result_nodes(self) -> None:
        if self.__old_result_remover is not None:
            self.__old_result_remover.join_nodes(
                fieldutil.get_field_result_removal_node_join_mode(self.field))
        self.close_resources()

    def notify_all_child_fields_updated(self) -> None:
        # It is important to calculate the field update stage after all of its child fields are updated,
        # since their results can affect the calculation.
        stage = self.field.get_update_stage()
        if self.__stage_to_defer < stage:
            self.__stage_to_defer = stage

        self.__are_all_child_fields_updated = True

        self.notify_update_progress_children_fields_are_updated()

    def notify_child_field_updated(self, childContext: FieldUpdateContext) -> None:
        self.field.notify_child_field_updated(childContext.parent_argument)

    def notify_field_area_changed(self, area: FieldArea) -> None:
        if area == FieldArea.Code:
            self.__update_results |= FieldUpdateResults.FieldCodeChanged
        elif area == FieldArea.Result:
            self.__update_results |= FieldUpdateResults.FieldResultChanged
        else:
            raise ArgumentOutOfRangeException("area")

        # Ancestor fields' codes are changed regardless of what area is changed for a descendant field.
        parent_context = self.parent_context
        while parent_context is not None:
            parent_context.__update_results |= FieldUpdateResults.FieldCodeChanged
            parent_context = parent_context.parent_context

    def notify_update_performed(self) -> None:
        self.__is_update_performed = True

    @property
    def parent_argument(self) -> IFieldArgument:
        return self.__parent_argument

    @property
    def parent_context(self) -> FieldUpdateContext:
        return self.parent if self.has_parent_context else None

    def remove_old_result_safe(self) -> Any:
        if self.__old_result_remover is None:
            self.__old_result_remover = NodeRemover(
                self.field.get_field_result_range(),
                fieldutil.get_field_old_result_removal_node_join_mode(self.field),
                False)
            self.__old_result_remover.remove_core()

        return FieldUpdateContext.FieldOldResultNodesCombiner(self)

    @property
    def requires_immediate_update(self) -> bool:
        return self.__requires_immediate_update

    def reset_aggregate_data(self) -> None:
        self.__has_any_value_provided_by_layout = fieldutil.is_computed_by_layout(self.field.type_)

    @property
    def stage_to_defer(self) -> FieldUpdateStage:
        return self.__stage_to_defer

    @stage_to_defer.setter
    def stage_to_defer(self, value: FieldUpdateStage) -> None:
        self.__stage_to_defer = value

    def to_string(self) -> str:
        field_code = self.field.get_field_code().strip().replace(controlchar.ParagraphBreak, "\\r")
        return "{} [Strategy: {}; ChildFieldsUpdated: {}; Skipped: {}; Performed: {}]".format(
            stringutil.ellipsisize(field_code, 25),
            self.field_update_strategy.name,
            self.are_all_child_fields_updated,
            self.is_update_skipped,
            self.is_update_performed)

    @property
    def topmost_parent_context_or_self(self) -> FieldUpdateContext:
        return self.parent_context.topmost_parent_context_or_self if self.has_parent_context else self

    @property
    def update_results(self) -> FieldUpdateResults:
        return self.__update_results

    @update_results.setter
    def update_results(self, value: FieldUpdateResults) -> None:
        self.__update_results = value

    def dd(self) -> None:
        if self.is_update_skipped:
            return

        super().dd()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()
