from __future__ import annotations
from typing import overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import stackextension
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.model.fields.fieldcharcounteroptions import FieldCharCounterOptions
    from aspose.words_foss.model.nodes.node import Node
else:
    stackextension = _lazy_import(globals(), 'stackextension', 'aspose.foundation.collections', 'stackextension')
    FieldChar = _lazy_import(globals(), 'FieldChar', 'aspose.words_foss.model.fields.nodes.fieldchar', 'FieldChar')
    FieldCharCounterOptions = _lazy_import(globals(), 'FieldCharCounterOptions', 'aspose.words_foss.model.fields.fieldcharcounteroptions', 'FieldCharCounterOptions')


class FieldCharCounter:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, isInFieldResult: bool, /) -> None: ...
    @overload
    def __init__(self, options: FieldCharCounterOptions, /) -> None: ...
    def __init__(self, isInFieldResult: bool | FieldCharCounterOptions = ..., /) -> None:
        if isInFieldResult is ...:
            options = FieldCharCounterOptions.Default
        elif isinstance(isInFieldResult, bool):
            options = (
                FieldCharCounterOptions.InFieldResult
                if isInFieldResult
                else FieldCharCounterOptions.Default
            )
        else:
            options = isInFieldResult
        self.__entered_field_code_count = 0
        self.__field_starts = []
        if (options & FieldCharCounterOptions.InFieldResult) == FieldCharCounterOptions.InFieldResult:
            self.__field_starts.append(None)
        self.__safe_mode = (options & FieldCharCounterOptions.SafeMode) == FieldCharCounterOptions.SafeMode

    @property
    def current_field(self) -> "FieldStart":
        return stackextension.top(self.__field_starts)

    @property
    def fields_depth(self) -> int:
        return len(self.__field_starts)

    @property
    def is_in_field(self) -> bool:
        return self.fields_depth != 0

    @property
    def is_in_field_code(self) -> bool:
        return self.__entered_field_code_count != 0

    @property
    def is_in_field_result(self) -> bool:
        return self.is_in_field and not self.is_in_field_code

    @staticmethod
    def is_valid_field_char(node: Node) -> bool:
        field_char = node if isinstance(node, FieldChar) else None
        if field_char is None:
            return False
        return not field_char.is_delete_revision

    def reduce_entered_field_code_count(self) -> None:
        self.__entered_field_code_count -= 1
        if self.__entered_field_code_count < 0:
            if self.__safe_mode:
                self.__entered_field_code_count = 0
            else:
                pass

    def reduce_entered_field_count(self) -> None:
        if self.fields_depth > 0 or not self.__safe_mode:
            self.__field_starts.pop()

    def visit_node(self, node: Node) -> None:
        if not FieldCharCounter.is_valid_field_char(node):
            return
        node_type = node.node_type
        if node_type == NodeType.FieldStart:
            self.__entered_field_code_count += 1
            self.__field_starts.append(node)
        elif node_type == NodeType.FieldSeparator:
            self.reduce_entered_field_code_count()
        elif node_type == NodeType.FieldEnd:
            field_end = node
            if not field_end.has_separator:
                self.reduce_entered_field_code_count()
            self.reduce_entered_field_count()