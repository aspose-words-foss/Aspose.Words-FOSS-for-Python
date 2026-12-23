from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitem import DmlDiagramLayoutNodeContentItem
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitemtype import DmlDiagramLayoutNodeContentItemType
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlalgorithmtype import DmlAlgorithmType
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.idmldiagramlayoutnodecontentitemvisitor import IDmlDiagramLayoutNodeContentItemVisitor
    from aspose.foundation.collections.generic.sortedstringlistgeneric import SortedStringListGeneric
else:
    DmlDiagramLayoutNodeContentItemType = _lazy_import(globals(), 'DmlDiagramLayoutNodeContentItemType', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitemtype', 'DmlDiagramLayoutNodeContentItemType')
    DmlAlgorithmType = _lazy_import(globals(), 'DmlAlgorithmType', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlalgorithmtype', 'DmlAlgorithmType')
    SortedStringListGeneric = _lazy_import(globals(), 'SortedStringListGeneric', 'aspose.foundation.collections.generic.sortedstringlistgeneric', 'SortedStringListGeneric')


class DmlAlgorithm(DmlDiagramLayoutNodeContentItem):
    def __init__(self) -> None:
        super().__init__()
        self.__type: DmlAlgorithmType = DmlAlgorithmType(0)
        self.__revision: int = 0
        self.__params: SortedStringListGeneric[str] = SortedStringListGeneric()

    def accept(self, visitor: IDmlDiagramLayoutNodeContentItemVisitor) -> None:
        visitor.visit_algorithm(self)

    @property
    def content_item_type(self) -> DmlDiagramLayoutNodeContentItemType:
        return DmlDiagramLayoutNodeContentItemType.Algorithm

    @property
    def params(self) -> SortedStringListGeneric[str]:
        return self.__params

    @property
    def revision(self) -> int:
        return self.__revision

    @revision.setter
    def revision(self, value: int) -> None:
        self.__revision = value

    @property
    def type_(self) -> DmlAlgorithmType:
        return self.__type

    @type_.setter
    def type_(self, value: DmlAlgorithmType) -> None:
        self.__type = value