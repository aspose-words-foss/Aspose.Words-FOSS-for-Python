from __future__ import annotations
import copy

from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitem import DmlDiagramLayoutNodeContentItem
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlchildorder import DmlChildOrder
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitemtype import DmlDiagramLayoutNodeContentItemType
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.idmldiagramlayoutnodecontentitemvisitor import IDmlDiagramLayoutNodeContentItemVisitor
else:
    DmlChildOrder = _lazy_import(globals(), 'DmlChildOrder', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlchildorder', 'DmlChildOrder')
    DmlDiagramLayoutNodeContentItemType = _lazy_import(globals(), 'DmlDiagramLayoutNodeContentItemType', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitemtype', 'DmlDiagramLayoutNodeContentItemType')


class DmlDiagramLayoutNode(DmlDiagramLayoutNodeContentItem):
    def __init__(self) -> None:
        super().__init__()
        self.__name: str = None
        self.__style_label: str = None
        self.__child_order: DmlChildOrder = DmlChildOrder.Bottom
        self.__move_with: str = None
        self.__content: list[DmlDiagramLayoutNodeContentItem] = None

    def accept(self, visitor: IDmlDiagramLayoutNodeContentItemVisitor) -> None:
        visitor.visit_layout_node(self)

    @property
    def child_order(self) -> DmlChildOrder:
        return self.__child_order

    @child_order.setter
    def child_order(self, value: DmlChildOrder) -> None:
        self.__child_order = value

    @property
    def content(self) -> list[DmlDiagramLayoutNodeContentItem]:
        return self.__content

    @content.setter
    def content(self, value: list[DmlDiagramLayoutNodeContentItem]) -> None:
        self.__content = value

    @property
    def content_item_type(self) -> DmlDiagramLayoutNodeContentItemType:
        return DmlDiagramLayoutNodeContentItemType.LayoutNode

    def deep_copy(self) -> DmlDiagramLayoutNodeContentItem:
        duplicate = copy.copy(self)
        duplicate.content = [item.deep_copy() for item in self.content]
        return duplicate

    @property
    def move_with(self) -> str:
        return self.__move_with

    @move_with.setter
    def move_with(self, value: str) -> None:
        self.__move_with = value

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value

    @property
    def style_label(self) -> str:
        return self.__style_label

    @style_label.setter
    def style_label(self, value: str) -> None:
        self.__style_label = value