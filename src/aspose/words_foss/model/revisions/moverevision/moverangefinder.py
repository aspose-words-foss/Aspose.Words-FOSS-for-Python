from __future__ import annotations
from typing import overload

from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from dotnet.exceptions import ArgumentNullException
    from aspose.words_foss.model.revisions.moverevision.moverangeend import MoveRangeEnd
    from aspose.words_foss.model.revisions.moverevision.moverangestart import MoveRangeStart
    from aspose.words_foss.model.revisions.moverevisiontype import MoveRevisionType
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    MoveRevisionType = _lazy_import(globals(), 'MoveRevisionType', 'aspose.words_foss.model.revisions.moverevisiontype', 'MoveRevisionType')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class MoveRangeFinder(DocumentVisitor):

    @overload
    def __init__(self, moveRangeId: int, isLookingForStart: bool, /) -> None: ...
    @overload
    def __init__(self, moveRangeName: str, isLookingForStart: bool, revisionType: MoveRevisionType, /) -> None: ...
    @overload
    def __init__(self, moveRangeId: int, isLookingForStart: bool, moveRangeName: str, searchByName: bool, revisionType: MoveRevisionType, /) -> None: ...
    def __init__(self, moveRangeId: int | str, isLookingForStart: bool, revisionType: MoveRevisionType | str = ..., searchByName: bool = ..., revisionType_5: MoveRevisionType = ..., /) -> None:
        super().__init__()
        if revisionType_5 is not ...:
            move_range_id = moveRangeId
            move_range_name = revisionType
            search_by_name = searchByName
            revision_type = revisionType_5
        elif isinstance(moveRangeId, str):
            move_range_id = -1
            move_range_name = moveRangeId
            search_by_name = True
            revision_type = revisionType
        else:
            move_range_id = moveRangeId
            move_range_name = ""
            search_by_name = False
            revision_type = MoveRevisionType.MoveTo
        self.__move_range_name: str = move_range_name
        self.__move_range_id: int = move_range_id
        self.__is_looking_for_start: bool = isLookingForStart
        self.__do_search_by_name: bool = search_by_name
        self.__revision_type: MoveRevisionType = revision_type
        self.__move_range_start: MoveRangeStart = None
        self.__move_range_end: MoveRangeEnd = None

    @staticmethod
    def find_move_range(node: Node, isMoveTo: bool) -> 'MoveRange':
        from aspose.words_foss.model.revisions.moverevision.moverange import MoveRange
        return MoveRange(node, isMoveTo)

    @staticmethod
    def find_move_range_end(node: Node, moveRangeId: int) -> MoveRangeEnd:
        if node is None:
            raise ArgumentNullException("node")
        finder = MoveRangeFinder(moveRangeId, False)
        node.accept(finder)
        return finder.__move_range_end

    @overload
    @staticmethod
    def find_move_range_start(node: Node, isMoveTo: bool, /) -> MoveRangeStart: ...
    @overload
    @staticmethod
    def find_move_range_start(node: Node, moveRangeId: int, /) -> MoveRangeStart: ...
    @staticmethod
    def find_move_range_start(node: Node, isMoveTo: bool | int, /) -> MoveRangeStart:
        if isinstance(isMoveTo, bool):
            node_type = NodeType.MoveToRangeStart if isMoveTo else NodeType.MoveFromRangeStart
            if node.is_composite:
                composite: CompositeNode = node
                start = composite.get_child(node_type, -1, True)
                if start is not None:
                    end = MoveRangeFinder.find_move_range_end(node.document, start.id)
                    return start if (end is not None and not end.is_ancestor_node(node)) else None
            return node.previous_pre_order_of_type(node.document, node_type)
        finder = MoveRangeFinder(isMoveTo, True)
        node.accept(finder)
        return finder.__move_range_start

    @staticmethod
    def find_move_range_start_by_name(node: Node, moveRangeName: str, revisionType: MoveRevisionType) -> MoveRangeStart:
        finder = MoveRangeFinder(moveRangeName, True, revisionType)
        node.accept(finder)
        return finder.__move_range_start

    def visit_move_from_range_end(self, moveFromRangeEnd: MoveRangeEnd) -> VisitorAction:
        return self.visit_range_end(moveFromRangeEnd)

    def visit_move_from_range_start(self, moveFromRangeStart: MoveRangeStart) -> VisitorAction:
        return self.visit_range_start(moveFromRangeStart, MoveRevisionType.MoveFrom)

    def visit_move_to_range_end(self, moveToRangeEnd: MoveRangeEnd) -> VisitorAction:
        return self.visit_range_end(moveToRangeEnd)

    def visit_move_to_range_start(self, moveToRangeStart: MoveRangeStart) -> VisitorAction:
        return self.visit_range_start(moveToRangeStart, MoveRevisionType.MoveTo)

    def visit_range_end(self, moveRangeEnd: MoveRangeEnd) -> VisitorAction:
        if self.__is_looking_for_start:
            return VisitorAction.Continue
        if self.__move_range_id != moveRangeEnd.id:
            return VisitorAction.Continue
        self.__move_range_end = moveRangeEnd
        return VisitorAction.Stop

    def visit_range_start(self, moveRangeStart: MoveRangeStart, revisionType: MoveRevisionType) -> VisitorAction:
        if not self.__is_looking_for_start:
            return VisitorAction.Continue
        if self.__do_search_by_name:
            if self.__revision_type == revisionType and self.__move_range_name == moveRangeStart.name:
                self.__move_range_start = moveRangeStart
                return VisitorAction.Stop
        else:
            if self.__move_range_id == moveRangeStart.id:
                self.__move_range_start = moveRangeStart
                return VisitorAction.Stop
        return VisitorAction.Continue