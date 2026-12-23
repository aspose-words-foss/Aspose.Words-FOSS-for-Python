from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar


class IFieldRemoverFilter(ABC):
    @abstractmethod
    def need_replace_field_with_result(self, fieldChar: "FieldChar") -> bool:
        raise NotImplementedError