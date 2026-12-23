from __future__ import annotations
from aspose.words_foss.model.fields.format.resultformat.ifieldresultformatapplier import IFieldResultFormatApplier
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange


class CompositeFieldResultFormatApplier(IFieldResultFormatApplier):
    def __init__(self) -> None:
        self.__appliers: list[IFieldResultFormatApplier] = []

    def add_applier(self, applier: IFieldResultFormatApplier) -> None:
        self.__appliers.append(applier)

    def apply_format(self, result: NodeRange) -> None:
        for applier in self.__appliers:
            applier.apply_format(result)