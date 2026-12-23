from __future__ import annotations

from typing import overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import stackextension
    from aspose.words_foss.model.revisions.editrevision import EditRevision
    from aspose.words_foss.model.revisions.editrevisiontype import EditRevisionType
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.revisions.moverevision.moverevision import MoveRevision
    from aspose.words_foss.model.revisions.moverevisiontype import MoveRevisionType
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.revisions.revisionbase import RevisionBase
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    stackextension = _lazy_import(globals(), 'stackextension', 'aspose.foundation.collections', 'stackextension')
    EditRevision = _lazy_import(globals(), 'EditRevision', 'aspose.words_foss.model.revisions.editrevision', 'EditRevision')
    EditRevisionType = _lazy_import(globals(), 'EditRevisionType', 'aspose.words_foss.model.revisions.editrevisiontype', 'EditRevisionType')
    MoveRevision = _lazy_import(globals(), 'MoveRevision', 'aspose.words_foss.model.revisions.moverevision.moverevision', 'MoveRevision')
    MoveRevisionType = _lazy_import(globals(), 'MoveRevisionType', 'aspose.words_foss.model.revisions.moverevisiontype', 'MoveRevisionType')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class StoryRevisionStack:
    def __init__(self, warningCallback: IWarningCallback, warningSource: WarningSource) -> None:
        self.__revision_stacks = []
        self.__warning_callback = warningCallback
        self.__warning_source = warningSource

    def apply(self, runPr: RunPr, node: Node) -> None:
        # If stack is empty there is nothing to apply.
        if len(self.__revision_stacks) == 0:
            return

        cur_revision_stack = self.__revision_stacks[-1]

        item = cur_revision_stack.peek_delete_revision()
        if item is not None:
            runPr.delete_revision = item.revision

        item = cur_revision_stack.peek_insert_revision()
        if item is not None:
            runPr.insert_revision = item.revision

        item = cur_revision_stack.peek_move_from_revision()
        if item is not None and (not item.is_move_range or self.is_move_revision_by_move_range(node)):
            runPr.move_from_revision = item.revision

        item = cur_revision_stack.peek_move_to_revision()
        if item is not None and (not item.is_move_range or self.is_move_revision_by_move_range(node)):
            runPr.move_to_revision = item.revision

    @staticmethod
    def is_move_revision_by_move_range(node: Node) -> bool:
        return node.get_ancestor(NodeType.OfficeMath) is not None

    def pop(self, revision: RevisionBase) -> RevisionBase:

        if len(self.__revision_stacks) == 0:
            return None

        cur_revision_stack = self.__revision_stacks[-1]

        move_revision = revision if isinstance(revision, MoveRevision) else None
        edit_revision = revision if isinstance(revision, EditRevision) else None

        if move_revision is not None:
            return self.pop_move_revision(move_revision, cur_revision_stack)

        if edit_revision is not None:
            if edit_revision.type_ == EditRevisionType.Deletion:
                return cur_revision_stack.pop_delete_revision().revision
            return cur_revision_stack.pop_insert_revision().revision


        return None

    def pop_move_revision(self, moveRevision: MoveRevision, curRevisionStack: StoryRevisionStack.RevisionStack) -> RevisionBase:
        if moveRevision.type_ == MoveRevisionType.MoveFrom:
            item = curRevisionStack.pop_move_from_revision()
        else:
            item = curRevisionStack.pop_move_to_revision()

        poped_revision = item.revision if item is not None else None

        if poped_revision is None and self.__warning_callback is not None:
            warn_info = WarningInfo(
                WarningType.UnexpectedContent,
                self.__warning_source,
                warningstrings.MoveStartMissed,
            )
            self.__warning_callback.warning(warn_info)

        return poped_revision

    def pop_story(self) -> None:
        self.__revision_stacks.pop()

    @overload
    def push(self, editRevision: EditRevision, /) -> None: ...
    @overload
    def push(self, moveRevision: MoveRevision, isMoveRange: bool, /) -> None: ...
    def push(self, editRevision: EditRevision | MoveRevision, isMoveRange: bool = ..., /) -> None:
        if len(self.__revision_stacks) == 0:
            self.push_story()

        cur_revision_stack = self.__revision_stacks[-1]

        if isMoveRange is ...:
            edit_revision = editRevision
            if edit_revision.type_ == EditRevisionType.Deletion:
                cur_revision_stack.push_delete_revision(edit_revision)
            else:
                cur_revision_stack.push_insert_revision(edit_revision)
        else:
            move_revision = editRevision
            if move_revision.type_ == MoveRevisionType.MoveFrom:
                cur_revision_stack.push_move_from_revision(move_revision, isMoveRange)
            else:
                cur_revision_stack.push_move_to_revision(move_revision, isMoveRange)

    def push_story(self) -> None:
        self.__revision_stacks.append(StoryRevisionStack.RevisionStack())

    class RevisionStack:
        def __init__(self) -> None:
            self.__pending_insert_revisions = []
            self.__pending_delete_revisions = []
            self.__pending_move_to_revisions = []
            self.__pending_move_from_revisions = []

        def peek_delete_revision(self) -> StoryRevisionStack.RevisionStackItem:
            return stackextension.top(self.__pending_delete_revisions)

        def peek_insert_revision(self) -> StoryRevisionStack.RevisionStackItem:
            return stackextension.top(self.__pending_insert_revisions)

        def peek_move_from_revision(self) -> StoryRevisionStack.RevisionStackItem:
            return stackextension.top(self.__pending_move_from_revisions)

        def peek_move_to_revision(self) -> StoryRevisionStack.RevisionStackItem:
            return stackextension.top(self.__pending_move_to_revisions)

        def pop_delete_revision(self) -> StoryRevisionStack.RevisionStackItem:
            return self.__pending_delete_revisions.pop()

        def pop_insert_revision(self) -> StoryRevisionStack.RevisionStackItem:
            return self.__pending_insert_revisions.pop()

        def pop_move_from_revision(self) -> StoryRevisionStack.RevisionStackItem:
            # WORDSNET-17529 Ignore moveFromRangeEnd, when moveFromRangeStart element is missing.
            if len(self.__pending_move_from_revisions) == 0:
                return None

            return self.__pending_move_from_revisions.pop()

        def pop_move_to_revision(self) -> StoryRevisionStack.RevisionStackItem:
            if len(self.__pending_move_to_revisions) == 0:
                return None

            return self.__pending_move_to_revisions.pop()

        def push_delete_revision(self, revision: EditRevision) -> None:
            self.__pending_delete_revisions.append(StoryRevisionStack.RevisionStackItem(revision))

        def push_insert_revision(self, revision: EditRevision) -> None:
            self.__pending_insert_revisions.append(StoryRevisionStack.RevisionStackItem(revision))

        def push_move_from_revision(self, revision: MoveRevision, isMoveRange: bool) -> None:
            self.__pending_move_from_revisions.append(StoryRevisionStack.RevisionStackItem(revision, isMoveRange))

        def push_move_to_revision(self, revision: MoveRevision, isMoveRange: bool) -> None:
            self.__pending_move_to_revisions.append(StoryRevisionStack.RevisionStackItem(revision, isMoveRange))

    class RevisionStackItem:
        @overload
        def __init__(self, revision: RevisionBase, /) -> None: ...
        @overload
        def __init__(self, revision: RevisionBase, isMoveRange: bool, /) -> None: ...
        def __init__(self, revision: RevisionBase, isMoveRange: bool = ..., /) -> None:
            if isMoveRange is ...:
                isMoveRange = False
            self.__revision = revision
            self.__is_move_range = isMoveRange

        @property
        def is_move_range(self) -> bool:
            return self.__is_move_range

        @property
        def revision(self) -> RevisionBase:
            return self.__revision