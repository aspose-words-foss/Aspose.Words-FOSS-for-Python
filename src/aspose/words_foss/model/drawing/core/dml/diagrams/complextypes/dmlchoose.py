from __future__ import annotations
import copy

from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitem import DmlDiagramLayoutNodeContentItem
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitemtype import DmlDiagramLayoutNodeContentItemType
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlotherwise import DmlOtherwise
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlwhen import DmlWhen
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.idmldiagramlayoutnodecontentitemvisitor import IDmlDiagramLayoutNodeContentItemVisitor
else:
    DmlDiagramLayoutNodeContentItemType = _lazy_import(globals(), 'DmlDiagramLayoutNodeContentItemType', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitemtype', 'DmlDiagramLayoutNodeContentItemType')


class DmlChoose(DmlDiagramLayoutNodeContentItem):
    def __init__(self) -> None:
        super().__init__()
        self.__name: str = None
        self.__if: list[DmlWhen] = None
        self.__else: DmlOtherwise = None

    def accept(self, visitor: IDmlDiagramLayoutNodeContentItemVisitor) -> None:
        visitor.visit_choose(self)

    @property
    def content_item_type(self) -> DmlDiagramLayoutNodeContentItemType:
        return DmlDiagramLayoutNodeContentItemType.Choose

    def deep_copy(self) -> DmlDiagramLayoutNodeContentItem:
        clone = copy.copy(self)

        clone.if_ = [dml_when.deep_copy() for dml_when in self.if_]

        if self.else_ is not None:
            clone.else_ = self.else_.deep_copy()

        return clone

    @property
    def else_(self) -> DmlOtherwise:
        return self.__else

    @else_.setter
    def else_(self, value: DmlOtherwise) -> None:
        self.__else = value

    @property
    def if_(self) -> list[DmlWhen]:
        return self.__if

    @if_.setter
    def if_(self, value: list[DmlWhen]) -> None:
        self.__if = value

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value