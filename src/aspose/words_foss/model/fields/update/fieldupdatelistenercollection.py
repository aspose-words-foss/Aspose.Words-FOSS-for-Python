from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.fields.update.fieldupdatelistenerresponse import FieldUpdateListenerResponse
    from aspose.words_foss.model.fields.update.fieldupdatepreferredstagestrategy import FieldUpdatePreferredStageStrategy
    from aspose.words_foss.model.fields.update.fieldupdatestrategy import FieldUpdateStrategy
    from aspose.words_foss.model.fields.update.ifieldupdatelistener import IFieldUpdateListener
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    FieldUpdatePreferredStageStrategy = _lazy_import(globals(), 'FieldUpdatePreferredStageStrategy', 'aspose.words_foss.model.fields.update.fieldupdatepreferredstagestrategy', 'FieldUpdatePreferredStageStrategy')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.update.fieldupdatecontext import FieldUpdateContext


class FieldUpdateListenerCollection:
    def __init__(self) -> None:
        self.__listeners: list[IFieldUpdateListener] | None = None

    def add(self, listener: IFieldUpdateListener) -> None:
        if self.is_empty:
            self.__listeners = []  # Create on the first demand.
        self.__listeners.append(listener)

    @property
    def is_empty(self) -> bool:
        return self.__listeners is None

    def notify_update(self, context: 'FieldUpdateContext') -> bool:
        if self.is_empty:
            return False
        for listener in self.__listeners:
            if listener.update(context):
                return True
        return False

    def notify_updated(self, context: 'FieldUpdateContext', strategy: FieldUpdateStrategy) -> None:
        if self.is_empty:
            return
        for listener in self.__listeners:
            listener.notify_updated(context, strategy)

    def notify_updating(self, field: 'Field', parentField: 'Field') -> FieldUpdateListenerResponse:
        if self.is_empty:
            return None

        listener_response = None

        for listener in self.__listeners:
            listener_response = listener.notify_updating(field, parentField)

            strategy = listener_response.preferred_stage_strategy
            if strategy == FieldUpdatePreferredStageStrategy.MainLoop:
                # Continue iterating.
                pass
            elif strategy == FieldUpdatePreferredStageStrategy.Skip:
                # Return immediately.
                return listener_response
            else:
                raise InvalidOperationException()

            field = listener_response.field

        return listener_response

    def remove(self, listener: IFieldUpdateListener) -> None:
        if self.is_empty:
            return

        if listener in self.__listeners:
            self.__listeners.remove(listener)

        if len(self.__listeners) == 0:
            self.__listeners = None