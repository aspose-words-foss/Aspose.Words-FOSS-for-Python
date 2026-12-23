from __future__ import annotations
import copy

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitemtype import DmlDiagramLayoutNodeContentItemType


class DmlDiagramLayoutNodeContentItem(DmlExtensionListSource):

    def accept(self, visitor: 'IDmlDiagramLayoutNodeContentItemVisitor') -> None:
        raise NotImplementedError

    @property
    def content_item_type(self) -> DmlDiagramLayoutNodeContentItemType:
        raise NotImplementedError

    def deep_copy(self) -> 'DmlDiagramLayoutNodeContentItem':
        return copy.copy(self)