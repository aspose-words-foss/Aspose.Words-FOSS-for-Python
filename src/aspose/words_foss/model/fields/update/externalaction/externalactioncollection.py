from __future__ import annotations
from aspose.words_foss.model.fields.update.fieldupdatestage import FieldUpdateStage
from aspose.foundation.base import enumutilpal
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.update.externalaction.iexternalaction import IExternalAction


class ExternalActionCollection:
    __field_update_stage_count: int = enumutilpal.get_effective_array_length(
        type(FieldUpdateStage.DeferredUpdateLayout), 3)

    def __init__(self) -> None:
        self.__actions_by_stages: list[object] = [None] * ExternalActionCollection.__field_update_stage_count

    def __stage_index(self, stage: FieldUpdateStage) -> int:
        index = int(stage)
        # C# array indexing never counts from the end and raises out of range.
        if not 0 <= index < len(self.__actions_by_stages):
            raise IndexError("Index was outside the bounds of the array.")
        return index

    def add(self, stage: FieldUpdateStage, action: IExternalAction) -> bool:
        actions = self.get_actions(stage)
        if actions is None:
            # Create on the first demand.
            actions = []
            self.set_actions(stage, actions)
        else:
            for action_to_test in actions:
                # Do not allow adding of an external action with the same id.
                if action.id == action_to_test.id:
                    return False

        actions.append(action)
        return True

    def get_actions(self, stage: FieldUpdateStage) -> list[IExternalAction]:
        return self.__actions_by_stages[self.__stage_index(stage)]

    def perform(self, stage: FieldUpdateStage) -> None:
        actions = self.get_actions(stage)
        if actions is None:
            return

        for action in actions:
            action.perform()

    def set_actions(self, stage: FieldUpdateStage, externalActions: list[IExternalAction]) -> None:
        self.__actions_by_stages[self.__stage_index(stage)] = externalActions