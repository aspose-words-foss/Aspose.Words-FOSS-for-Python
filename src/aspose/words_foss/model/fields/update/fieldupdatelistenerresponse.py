from typing import TYPE_CHECKING

from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdatecleanupactions import FieldUpdateCleanupActions
from aspose.words_foss.model.fields.update.fieldupdatepreferredstagestrategy import FieldUpdatePreferredStageStrategy

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field


class FieldUpdateListenerResponse:
    Default: "FieldUpdateListenerResponse"

    def __init__(
        self,
        field: "Field",
        preferredStageStrategy: FieldUpdatePreferredStageStrategy,
        requiresImmediateUpdate: bool,
        baseCleanupActions: FieldUpdateCleanupActions,
    ) -> None:
        self.__field = field
        self.__preferred_stage_strategy = preferredStageStrategy
        self.__requires_immediate_update = requiresImmediateUpdate
        self.__base_cleanup_actions = baseCleanupActions

    @property
    def base_cleanup_actions(self) -> FieldUpdateCleanupActions:
        return self.__base_cleanup_actions

    @property
    def field(self) -> "Field":
        return self.__field

    @property
    def preferred_stage_strategy(self) -> FieldUpdatePreferredStageStrategy:
        return self.__preferred_stage_strategy

    @property
    def requires_immediate_update(self) -> bool:
        return self.__requires_immediate_update


FieldUpdateListenerResponse.Default = FieldUpdateListenerResponse(
    None,
    FieldUpdatePreferredStageStrategy.MainLoop,
    False,
    FieldUpdateCleanupActions.None_,
)