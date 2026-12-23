from __future__ import annotations
from typing import overload

from aspose.words_foss.model.fields.fieldextractor import FieldExtractor
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fieldtype import FieldType


class FieldExtractorToCollection(FieldExtractor):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, isDeep: bool, /) -> None: ...
    @overload
    def __init__(self, isDeep: bool, /, *fieldTypes: FieldType) -> None: ...
    def __init__(self, isDeep: bool = ..., /, *fieldTypes: FieldType) -> None:
        if isDeep is ...:
            isDeep = False
        super().__init__(*fieldTypes)
        self.__fields: list[Field] = []
        self.__is_deep: bool = isDeep

    @property
    def fields(self) -> list[Field]:
        return self.__fields

    def on_field_extracted(self) -> None:
        if self.__is_deep or not self.is_in_field:
            self.__fields.append(self.current_field)