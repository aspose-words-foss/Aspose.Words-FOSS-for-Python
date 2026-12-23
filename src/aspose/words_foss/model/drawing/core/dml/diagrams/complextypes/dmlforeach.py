from __future__ import annotations
import copy as _copy

from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitem import DmlDiagramLayoutNodeContentItem
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitemtype import DmlDiagramLayoutNodeContentItemType
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmliteratorattributes import DmlIteratorAttributes
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.idmldiagramlayoutnodecontentitemvisitor import IDmlDiagramLayoutNodeContentItemVisitor
else:
    DmlDiagramLayoutNodeContentItemType = _lazy_import(globals(), 'DmlDiagramLayoutNodeContentItemType', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitemtype', 'DmlDiagramLayoutNodeContentItemType')
    DmlIteratorAttributes = _lazy_import(globals(), 'DmlIteratorAttributes', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmliteratorattributes', 'DmlIteratorAttributes')


class DmlForEach(DmlDiagramLayoutNodeContentItem):

    def __init__(self) -> None:
        super().__init__()
        self.__name: str = None
        self.__reference: str = None
        self.__iterator_attributes: DmlIteratorAttributes = DmlIteratorAttributes()
        self.__content: list[DmlDiagramLayoutNodeContentItem] = None

    def accept(self, visitor: IDmlDiagramLayoutNodeContentItemVisitor) -> None:
        visitor.visit_for_each(self)

    @property
    def content(self) -> list[DmlDiagramLayoutNodeContentItem]:
        return self.__content

    @content.setter
    def content(self, value: list[DmlDiagramLayoutNodeContentItem]) -> None:
        self.__content = value

    @property
    def content_item_type(self) -> DmlDiagramLayoutNodeContentItemType:
        return DmlDiagramLayoutNodeContentItemType.ForEach

    def deep_copy(self) -> DmlDiagramLayoutNodeContentItem:
        clone = _copy.copy(self)
        clone.content = []
        for item in self.content:
            clone.content.append(item.deep_copy())
        return clone

    @property
    def iterator_attributes(self) -> DmlIteratorAttributes:
        return self.__iterator_attributes

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value

    @property
    def reference(self) -> str:
        return self.__reference

    @reference.setter
    def reference(self, value: str) -> None:
        self.__reference = value