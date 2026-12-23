from __future__ import annotations
from typing import overload

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.fieldfactory import create_field
    from aspose.words_foss.model.fields.fields.mailmerge.fieldmergefield import FieldMergeField
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    create_field = _lazy_import(globals(), 'create_field', 'aspose.words_foss.model.fields.fieldfactory', 'create_field')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class MergeFieldFinder(DocumentVisitor):
    def __init__(self) -> None:
        super().__init__()
        self.__field_name: str = None
        self.__is_in_merge_field: bool = False
        self.__field_start: FieldStart = None
        self.__field_separator: FieldSeparator = None
        self.__field: FieldMergeField = None

    @staticmethod
    def find_merge_field(node: Node, fieldName: str) -> FieldMergeField:
        finder = MergeFieldFinder()
        finder.__field_name = fieldName
        node.accept(finder)
        return finder.__field

    # One function for both C# overloads: `self` is the instance in an instance call
    # and the first argument in a static call, so this def is not a staticmethod.
    @overload
    @staticmethod
    def find_merge_field_from_node(currentNode: Node, fieldName: str, /) -> FieldMergeField: ...
    @overload
    @staticmethod
    def find_merge_field_from_node(self, currentNode: Node, /) -> bool: ...
    def find_merge_field_from_node(currentNode: Node, fieldName: str = ..., /) -> FieldMergeField | bool:
        if isinstance(currentNode, MergeFieldFinder):
            finder = currentNode
            node = fieldName
            while True:
                child = node
                while child is not None:
                    if not child.accept(finder):
                        return False
                    child = child.next_sibling
                if node.parent_node is None or node.parent_node.next_sibling is None:
                    return False
                node = node.parent_node.next_sibling
        finder = MergeFieldFinder()
        finder.__field_name = fieldName
        finder.find_merge_field_from_node(currentNode)
        if finder.__field is not None:
            return finder.__field
        if isinstance(currentNode, Document):
            return None
        currentNode.document.accept(finder)
        return finder.__field

    def visit_field_end(self, fieldEnd: FieldEnd) -> VisitorAction:
        # Find fields from nodes without delete revision only.
        if not fieldEnd.is_visitor_acceptable(self):
            return VisitorAction.Continue
        if self.__is_in_merge_field:
            field = create_field(self.__field_start, self.__field_separator, fieldEnd)
            if stringutil.equals_ignore_case(field.field_name_no_prefix, self.__field_name):
                # Set the result and terminate further search.
                self.__field = field
                return VisitorAction.Stop
        return VisitorAction.Continue

    def visit_field_separator(self, fieldSeparator: FieldSeparator) -> VisitorAction:
        # Find fields from nodes without delete revision only.
        if not fieldSeparator.is_visitor_acceptable(self):
            return VisitorAction.Continue
        if self.__is_in_merge_field:
            self.__field_separator = fieldSeparator
        return VisitorAction.Continue

    def visit_field_start(self, fieldStart: FieldStart) -> VisitorAction:
        # Find fields from nodes without delete revision only.
        if not fieldStart.is_visitor_acceptable(self):
            return VisitorAction.Continue
        self.__is_in_merge_field = (fieldStart.field_type == FieldType.FieldMergeField)
        if self.__is_in_merge_field:
            self.__field_start = fieldStart
        return VisitorAction.Continue

    @property
    def visits_deleted_nodes(self) -> bool:
        return False