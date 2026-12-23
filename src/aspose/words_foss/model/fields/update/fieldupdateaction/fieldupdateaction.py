from __future__ import annotations
from aspose.words_foss.model.document.document import Document
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field


class FieldUpdateAction:
    def __init__(self, field: Field) -> None:
        self.__field = field

    @property
    def document(self) -> Document:
        return self.field.fetch_document()

    @property
    def field(self) -> Field:
        return self.__field

    def perform(self) -> None:
        raise NotImplementedError