from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.revisions.moverevision.moverangeend import MoveRangeEnd
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.revisions.moverevision.moverangefinder import MoveRangeFinder
else:
    MoveRangeFinder = _lazy_import(globals(), 'MoveRangeFinder', 'aspose.words_foss.model.revisions.moverevision.moverangefinder', 'MoveRangeFinder')

if TYPE_CHECKING:
    from aspose.words_foss.model.revisions.displacedbytype import DisplacedByType
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor


class MoveFromRangeEnd(MoveRangeEnd):
    def __init__(self, doc: 'DocumentBase', id: int, displacedBy: 'DisplacedByType') -> None:
        super().__init__(doc, id, displacedBy)

    def accept(self, visitor: 'DocumentVisitor') -> bool:
        return self.visitor_action_to_bool(visitor.visit_move_from_range_end(self))

    @property
    def move_from_range_start(self) -> 'MoveFromRangeStart':
        from aspose.words_foss.model.revisions.moverevision.movefromrangestart import MoveFromRangeStart

        found = MoveRangeFinder.find_move_range_start(self.document, self.id)
        if found is not None and not isinstance(found, MoveFromRangeStart):
            raise TypeError(
                f"Unable to cast object of type '{type(found).__name__}' "
                f"to type 'MoveFromRangeStart'."
            )
        return found

    @property
    def node_type(self) -> NodeType:
        return NodeType.MoveFromRangeEnd