from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.fields.update.fielddisplayrangetype import FieldDisplayRangeType


class FieldDisplayResult:
    def __init__(self, range: NodeRange, resultType: FieldDisplayRangeType) -> None:
        self.__range = range
        self.__range_type = resultType

    @property
    def range(self) -> NodeRange:
        return self.__range

    @property
    def range_type(self) -> FieldDisplayRangeType:
        return self.__range_type