from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitem import DmlDiagramLayoutNodeContentItem
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlconstraint import DmlConstraint
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitemtype import DmlDiagramLayoutNodeContentItemType
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.idmldiagramlayoutnodecontentitemvisitor import IDmlDiagramLayoutNodeContentItemVisitor
else:
    DmlDiagramLayoutNodeContentItemType = _lazy_import(globals(), 'DmlDiagramLayoutNodeContentItemType', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitemtype', 'DmlDiagramLayoutNodeContentItemType')


class DmlConstraintList(DmlDiagramLayoutNodeContentItem):

    def __init__(self) -> None:
        super().__init__()
        self.__values: list[DmlConstraint] = None

    @classmethod
    def _static_init(cls) -> None:
        cls.__empty = cls()
        cls.__empty.values = []

    def accept(self, visitor: IDmlDiagramLayoutNodeContentItemVisitor) -> None:
        visitor.visit_constraint_list(self)

    @property
    def content_item_type(self) -> DmlDiagramLayoutNodeContentItemType:
        return DmlDiagramLayoutNodeContentItemType.ConstraintList

    def deep_copy(self) -> DmlDiagramLayoutNodeContentItem:
        duplicate = copy.copy(self)
        duplicate.values = []
        for constraint in self.values:
            duplicate.values.append(constraint)
        return duplicate

    @staticmethod
    def empty() -> DmlConstraintList:
        return DmlConstraintList.__empty

    @property
    def values(self) -> list[DmlConstraint]:
        return self.__values

    @values.setter
    def values(self, value: list[DmlConstraint]) -> None:
        self.__values = value


DmlConstraintList._static_init()