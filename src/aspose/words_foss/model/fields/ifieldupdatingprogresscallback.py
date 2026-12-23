from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldupdatingprogressargs import FieldUpdatingProgressArgs


class IFieldUpdatingProgressCallback(ABC):

    @abstractmethod
    def notify(self, args: FieldUpdatingProgressArgs) -> None:
        raise NotImplementedError