from __future__ import annotations
from aspose.words_foss.model.fields.fieldresult.ifieldresult import IFieldResult
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange


class FieldResult(IFieldResult):
    def __init__(self, value: Constant) -> None:
        self.__value: Constant = value

    def get_field_result_range(self) -> NodeRange:
        return None

    def get_field_result_value(self) -> Constant:
        return self.__value