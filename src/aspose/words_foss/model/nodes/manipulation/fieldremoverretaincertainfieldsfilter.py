from __future__ import annotations
from aspose.words_foss.model.nodes.manipulation.ifieldremoverfilter import IFieldRemoverFilter
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.model.fields.fieldtype import FieldType
else:
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')


class FieldRemoverRetainCertainFieldsFilter(IFieldRemoverFilter):
    def __init__(self, *fieldTypes: FieldType) -> None:
        self.__field_types: HashSetGeneric[FieldType] = HashSetGeneric()
        for field_type in fieldTypes:
            self.__field_types.add(field_type)

    def need_replace_field_with_result(self, fieldChar: FieldChar) -> bool:
        return not self.__field_types.contains(fieldChar.field_type)