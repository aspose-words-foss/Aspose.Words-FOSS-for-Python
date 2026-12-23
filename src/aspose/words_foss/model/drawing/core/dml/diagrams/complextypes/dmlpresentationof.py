from __future__ import annotations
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


class DmlPresentationOf(DmlDiagramLayoutNodeContentItem):

    def __init__(self) -> None:
        super().__init__()
        self.__iterator_attributes: DmlIteratorAttributes = DmlIteratorAttributes()

    def accept(self, visitor: IDmlDiagramLayoutNodeContentItemVisitor) -> None:
        visitor.visit_presentation_of(self)

    @property
    def content_item_type(self) -> DmlDiagramLayoutNodeContentItemType:
        return DmlDiagramLayoutNodeContentItemType.PresentationOf

    @property
    def iterator_attributes(self) -> DmlIteratorAttributes:
        return self.__iterator_attributes