from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field


class IFieldUpdatingCallback(ABC):

    @abstractmethod
    def field_updated(self, field: "Field") -> None:
        raise NotImplementedError

    @abstractmethod
    def field_updating(self, field: "Field") -> None:
        raise NotImplementedError