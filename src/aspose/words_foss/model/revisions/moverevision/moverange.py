from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.revisions.moverevision.moverangeend import MoveRangeEnd
    from aspose.words_foss.model.revisions.moverevision.moverangefinder import MoveRangeFinder
    from aspose.words_foss.model.revisions.moverevision.moverangestart import MoveRangeStart
    from aspose.words_foss.model.revisions.moverevision.movetorangestart import MoveToRangeStart
    from aspose.words_foss.model.nodes.node import Node
else:
    MoveRangeFinder = _lazy_import(globals(), 'MoveRangeFinder', 'aspose.words_foss.model.revisions.moverevision.moverangefinder', 'MoveRangeFinder')
    MoveToRangeStart = _lazy_import(globals(), 'MoveToRangeStart', 'aspose.words_foss.model.revisions.moverevision.movetorangestart', 'MoveToRangeStart')


class MoveRange:
    @overload
    def __init__(self, start: MoveRangeStart, /) -> None: ...
    @overload
    def __init__(self, node: Node, isMoveTo: bool, /) -> None: ...
    def __init__(self, start: MoveRangeStart | Node, isMoveTo: bool = ..., /) -> None:
        if isMoveTo is ...:
            self.__start = start
            if self.__start is not None:
                self.__end = MoveRangeFinder.find_move_range_end(start.document, start.id)
            else:
                self.__end = None
        else:
            self.__start = MoveRangeFinder.find_move_range_start(start, isMoveTo)
            if self.__start is not None:
                self.__end = MoveRangeFinder.find_move_range_end(start.document, self.__start.id)
            else:
                self.__end = None

    @property
    def end(self) -> MoveRangeEnd:
        return self.__end

    @property
    def is_defined(self) -> bool:
        if self.__start is None:
            return False

        if self.__end is None:
            return False

        if self.__start.is_removed:
            return False

        if self.__end.is_removed:
            return False

        return True

    @property
    def is_empty(self) -> bool:
        if not self.is_defined:
            return False

        from aspose.words_foss.model.revisions import revisionutil

        # Check that between move range start and end doesn't exist any node with corresponding move revision.
        # WORDSNET-15479 Also we can accept only one revision, in this case we must keep move range.
        # Such complex check because in some cases(see TestJira14682) move range start
        # might be located at the end of the previous node.
        node = self.__start.next_pre_order(self.__end)
        while node is not None:
            if revisionutil.has_move_revision(node, self.is_move_to):
                return False

            node = node.next_pre_order(self.__end)

        return True

    @property
    def is_move_to(self) -> bool:
        return isinstance(self.__start, MoveToRangeStart)

    def remove(self) -> None:
        self.__start.remove()
        self.__end.remove()

    @property
    def start(self) -> MoveRangeStart:
        return self.__start