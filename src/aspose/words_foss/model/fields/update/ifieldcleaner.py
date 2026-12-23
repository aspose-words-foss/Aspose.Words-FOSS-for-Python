from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.update.fieldupdatecontext import FieldUpdateContext
    from aspose.words_foss.model.text.paragraph import Paragraph


class IFieldCleaner(ABC):
    @abstractmethod
    def finalize_cleanup(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def remove_empty_paragraph(self, paragraph: "Paragraph") -> bool:
        raise NotImplementedError

    @abstractmethod
    def remove_field_code(self, context: "FieldUpdateContext") -> bool:
        raise NotImplementedError