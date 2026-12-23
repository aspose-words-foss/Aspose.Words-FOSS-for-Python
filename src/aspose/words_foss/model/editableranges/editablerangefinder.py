from __future__ import annotations
from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.editableranges.editablerangeend import EditableRangeEnd
    from aspose.words_foss.model.editableranges.editablerangestart import EditableRangeStart
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class EditableRangeFinder(DocumentVisitor):
    def __init__(self, editableRangeId: int, isLookingForStart: bool) -> None:
        super().__init__()
        self.__editable_range_id: int = editableRangeId
        self.__is_looking_for_start: bool = isLookingForStart
        self.__editable_range_start: EditableRangeStart = None
        self.__editable_range_end: EditableRangeEnd = None

    @staticmethod
    def fetch_editable_range_end(node: Node, editableRangeId: int) -> EditableRangeEnd:
        result = EditableRangeFinder.find_editable_range_end(node, editableRangeId)
        if result is None:
            raise InvalidOperationException(
                f"Cannot find an editable range with Id='{editableRangeId}' in the document.")
        return result

    @staticmethod
    def fetch_editable_range_start(node: Node, editableRangeId: int) -> EditableRangeStart:
        result = EditableRangeFinder.find_editable_range_start(node, editableRangeId)
        if result is None:
            raise InvalidOperationException(
                f"Cannot find an editable range with Id='{editableRangeId}' in the document.")
        return result

    @staticmethod
    def find_editable_range_end(node: Node, editableRangeId: int) -> EditableRangeEnd:
        if node is None:
            raise ArgumentNullException("node")

        finder = EditableRangeFinder(editableRangeId, False)
        node.accept(finder)
        return finder.__editable_range_end

    @staticmethod
    def find_editable_range_start(node: Node, editableRangeId: int) -> EditableRangeStart:
        finder = EditableRangeFinder(editableRangeId, True)
        node.accept(finder)
        return finder.__editable_range_start

    def visit_editable_range_end(self, editableRangeEnd: EditableRangeEnd) -> VisitorAction:
        if (not self.__is_looking_for_start) and (self.__editable_range_id == editableRangeEnd.id):
            self.__editable_range_end = editableRangeEnd
            return VisitorAction.Stop

        return VisitorAction.Continue

    def visit_editable_range_start(self, editableRangeStart: EditableRangeStart) -> VisitorAction:
        if self.__is_looking_for_start and (self.__editable_range_id == editableRangeStart.id):
            self.__editable_range_start = editableRangeStart
            return VisitorAction.Stop

        return VisitorAction.Continue