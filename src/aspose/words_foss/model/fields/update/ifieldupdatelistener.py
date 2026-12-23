from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.update.fieldupdatelistenerresponse import FieldUpdateListenerResponse
    from aspose.words_foss.model.fields.update.fieldupdatestrategy import FieldUpdateStrategy

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.update.fieldupdatecontext import FieldUpdateContext


class IFieldUpdateListener(ABC):
    @abstractmethod
    def notify_updated(self, context: "FieldUpdateContext", strategy: FieldUpdateStrategy) -> None:
        raise NotImplementedError

    @abstractmethod
    def notify_updating(self, field: "Field", parentField: "Field") -> FieldUpdateListenerResponse:
        raise NotImplementedError

    @abstractmethod
    def update(self, context: "FieldUpdateContext") -> bool:
        raise NotImplementedError