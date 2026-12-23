from __future__ import annotations
from aspose.words_foss.model.nodes.manipulation.ifieldremoverfilter import IFieldRemoverFilter
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar


class FieldRemoverDefaultFilter(IFieldRemoverFilter):
    Instance: IFieldRemoverFilter

    def __init__(self) -> None:
        super().__init__()

    def need_replace_field_with_result(self, fieldChar: FieldChar) -> bool:
        return True


FieldRemoverDefaultFilter.Instance = FieldRemoverDefaultFilter()