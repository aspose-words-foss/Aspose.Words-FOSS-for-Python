from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitem import DmlDiagramLayoutNodeContentItem
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitemtype import DmlDiagramLayoutNodeContentItemType
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlnumericrule import DmlNumericRule
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.idmldiagramlayoutnodecontentitemvisitor import IDmlDiagramLayoutNodeContentItemVisitor
else:
    DmlDiagramLayoutNodeContentItemType = _lazy_import(globals(), 'DmlDiagramLayoutNodeContentItemType', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitemtype', 'DmlDiagramLayoutNodeContentItemType')


class DmlNumericRuleList(DmlDiagramLayoutNodeContentItem):

    def __init__(self) -> None:
        super().__init__()
        self.__values: list[DmlNumericRule] = None

    @classmethod
    def _static_init(cls) -> None:
        cls.__empty = cls()
        cls.__empty.values = []

    def accept(self, visitor: IDmlDiagramLayoutNodeContentItemVisitor) -> None:
        visitor.visit_rule_list(self)

    @property
    def content_item_type(self) -> DmlDiagramLayoutNodeContentItemType:
        return DmlDiagramLayoutNodeContentItemType.NumericRuleList

    def deep_copy(self) -> DmlDiagramLayoutNodeContentItem:
        duplicate = copy.copy(self)
        source = self.values
        duplicate.values = []
        for value in source:
            duplicate.values.append(value.deep_copy())
        return duplicate

    @staticmethod
    def empty() -> DmlNumericRuleList:
        return DmlNumericRuleList.__empty

    @property
    def values(self) -> list[DmlNumericRule]:
        return self.__values

    @values.setter
    def values(self, value: list[DmlNumericRule]) -> None:
        self.__values = value


DmlNumericRuleList._static_init()