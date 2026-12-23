from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.nodes.navigation.documentposition import DocumentPosition
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.nodes.manipulation.nodetextcollectoroptions import NodeTextCollectorOptions
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    DocumentPosition = _lazy_import(globals(), 'DocumentPosition', 'aspose.words_foss.model.nodes.navigation.documentposition', 'DocumentPosition')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    NodeTextCollectorOptions = _lazy_import(globals(), 'NodeTextCollectorOptions', 'aspose.words_foss.model.nodes.manipulation.nodetextcollectoroptions', 'NodeTextCollectorOptions')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart


class FieldBundle:
    class FieldNestingLevel:
        def __init__(self, isForward: bool, startFromTop: bool) -> None:
            self.__is_forward: bool = isForward
            self.__value: int = self.top_value if startFromTop else 0

        def accept_field_end(self) -> bool:
            boundary_value = 0 if self.__is_forward else -1
            self.__value -= 1
            return self.__value == boundary_value

        def accept_field_start(self) -> bool:
            boundary_value = 1 if self.__is_forward else 0
            self.__value += 1
            return self.__value == boundary_value

        @property
        def is_top(self) -> bool:
            return self.__value == self.top_value

        @property
        def top_value(self) -> int:
            return 1 if self.__is_forward else -1

    @overload
    def __init__(self, start: "FieldStart", separator: FieldSeparator, end: FieldEnd, /) -> None: ...
    @overload
    def __init__(self) -> None: ...
    def __init__(self, start: "FieldStart" = ..., separator: FieldSeparator = ..., end: FieldEnd = ..., /) -> None:
        self.__start = None if start is ... else start
        self.__separator = None if separator is ... else separator
        self.__end = None if end is ... else end

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, FieldBundle):
            return NotImplemented
        return (
            self.__start == other.__start
            and self.__separator == other.__separator
            and self.__end == other.__end
        )

    @staticmethod
    def create_invalid_model_exception() -> InvalidOperationException:
        return InvalidOperationException("Invalid document model. Operation can not be completed.")

    def determine_field_type(self) -> None:
        self.field_type = self.parse_field_type()

    @property
    def end(self) -> FieldEnd:
        return self.__end

    @end.setter
    def end(self, value: FieldEnd) -> None:
        self.__end = value

    @property
    def field_code_end(self) -> FieldChar:
        return self.__separator if self.__separator is not None else self.__end

    @property
    def field_type(self) -> FieldType:
        return self.__start.field_type

    @field_type.setter
    def field_type(self, value: FieldType) -> None:
        self.__start.field_type = value
        self.__end.field_type = value
        if self.__separator is not None:
            self.__separator.field_type = value

    def fill_field_bundle_one_way(self, fieldChar: FieldChar, isForward: bool) -> None:
        is_field_separator = fieldChar.node_type == NodeType.FieldSeparator
        nesting_level = FieldBundle.FieldNestingLevel(isForward, is_field_separator)
        if is_field_separator:
            # We need to set the bundle's field separator to null in case when we are moving from a field separator
            # to be able to determine that we encounter not more than one corresponding field separator while moving.
            self.__separator = None

        current_position = (
            DocumentPosition.create_position_after(fieldChar)
            if isForward
            else DocumentPosition.create_position_before(fieldChar)
        )

        while True:  # Return inside.
            current_node = current_position.node
            node_type = current_node.node_type
            if node_type == NodeType.FieldStart:
                if nesting_level.accept_field_start():
                    self.__start = current_node
                    FieldBundle.validate_field_char(self.__start, fieldChar)

                    # If we are moving backward and the corresponding field start is found, it's time to return.
                    if not isForward:
                        return
            elif node_type == NodeType.FieldSeparator:
                if nesting_level.is_top:
                    # If we encountered more than one corresponding field separator while moving then the model is invalid.
                    if self.__separator is not None:
                        raise FieldBundle.create_invalid_model_exception()
                    self.__separator = current_node
                    FieldBundle.validate_field_char(self.__separator, fieldChar)
            elif node_type == NodeType.FieldEnd:
                if nesting_level.accept_field_end():
                    self.__end = current_node
                    FieldBundle.validate_field_char(self.__end, fieldChar)

                    # If we are moving forward and the corresponding field end is found, it's time to return.
                    if isForward:
                        return

            # Move to the next node.
            while True:
                # If the movement is failed then the model is invalid, i.e. a field start must have
                # the corresponding field end and vice versa.
                if not current_position.move(None, isForward, True, True, False, False):
                    raise FieldBundle.create_invalid_model_exception()
                if current_position.node is not current_node:
                    break

    def get_field(self) -> "Field":
        from aspose.words_foss.model.fields import fieldfactory

        # The C# passes this bundle by value, so the factory receives a copy of it.
        return fieldfactory.create_field(FieldBundle(self.__start, self.__separator, self.__end))

    @staticmethod
    def get_field_bundle(fieldChar: FieldChar) -> FieldBundle:
        field_bundle = FieldBundle.get_field_bundle_no_separator_check(fieldChar)

        # We must find the corresponding field separator if the field end specifies that it has one and
        # we must not find it otherwise. If it is not satisfied then the model is invalid.
        if field_bundle.end.has_separator != (field_bundle.separator is not None):
            raise FieldBundle.create_invalid_model_exception()

        return field_bundle

    @staticmethod
    def get_field_bundle_no_separator_check(fieldChar: FieldChar) -> FieldBundle:
        field_bundle = FieldBundle()
        node_type = fieldChar.node_type
        if node_type == NodeType.FieldStart:
            field_bundle.fill_field_bundle_one_way(fieldChar, True)
        elif node_type == NodeType.FieldSeparator:
            field_bundle.fill_field_bundle_one_way(fieldChar, True)
            field_bundle.fill_field_bundle_one_way(fieldChar, False)
        elif node_type == NodeType.FieldEnd:
            field_bundle.fill_field_bundle_one_way(fieldChar, False)
        else:
            # A field char can not have a node type other than one of the listed above.
            # If it has then the model is invalid.
            raise FieldBundle.create_invalid_model_exception()

        return field_bundle

    @overload
    def get_field_code(self) -> str: ...
    @overload
    def get_field_code(self, includeChildFieldCodes: bool, /) -> str: ...
    def get_field_code(self, includeChildFieldCodes: bool = ..., /) -> str:
        if includeChildFieldCodes is ...:
            includeChildFieldCodes = True

        from aspose.words_foss.model.nodes.manipulation.nodetextcollector import NodeTextCollector

        options = NodeTextCollectorOptions()
        hidden = self.__start.font.hidden
        options.allow_hidden_text = hidden
        options.allow_deleted_text = hidden
        options.is_field_result_mode = not includeChildFieldCodes
        return NodeTextCollector.get_text(self.__start, False, self.field_code_end, False, options)

    def get_field_code_limited(self, allowHiddenText: bool) -> str:
        from aspose.words_foss.model.fields import fieldutil

        builder = StringBuilder()
        cur_node = self.__start.next_sibling
        field_code_end = self.field_code_end

        field_depth = 0
        while cur_node is not None and cur_node is not field_code_end:
            break_loop = False
            node_type = cur_node.node_type
            if node_type == NodeType.Run:
                if field_depth == 0 and (allowHiddenText or not cur_node.is_hidden_or_deleted):
                    builder.append(cur_node.get_text())
            elif node_type == NodeType.FieldStart:
                if fieldutil.is_dead(cur_node.field_type):
                    field_depth += 1
                # WORDSNET-5572 put whole content of INCLUDEPICTURE field into SourceFullname (in field code), include nested fields
                elif self.__start.field_type != FieldType.FieldIncludePicture:
                    # WORDSNET-5997 We should prevent the reading runs of nested field because it might lead to wrong field type determination.
                    break_loop = field_depth == 0
            elif node_type == NodeType.FieldEnd:
                if fieldutil.is_dead(cur_node.field_type):
                    field_depth -= 1

            if break_loop:
                break

            cur_node = cur_node.next_sibling

        return builder.to_string()

    @property
    def has_separator(self) -> bool:
        return self.__separator is not None

    @property
    def is_dirty(self) -> bool:
        return self.__start.is_dirty

    @is_dirty.setter
    def is_dirty(self, value: bool) -> None:
        self.__start.is_dirty = value
        self.__end.is_dirty = value
        if self.__separator is not None:
            self.__separator.is_dirty = value

    @property
    def is_locked(self) -> bool:
        return self.__start.is_locked

    @is_locked.setter
    def is_locked(self, value: bool) -> None:
        self.__start.is_locked = value
        self.__end.is_locked = value
        if self.__separator is not None:
            self.__separator.is_locked = value

    def parse_field_type(self) -> FieldType:
        from aspose.words_foss.model.fields import fieldutil

        if self.__start.parent_node is not self.field_code_end.parent_node:
            field_code = self.get_field_code()
        else:
            field_code = self.get_field_code_limited(self.__start.is_hidden_or_deleted)
        return fieldutil.get_field_type(field_code)

    def remove_field_nodes(self) -> None:
        if self.__start is not None:
            self.__start.remove()

        if self.__separator is not None:
            self.__separator.remove()

        if self.__end is not None:
            self.__end.remove()

    @property
    def separator(self) -> FieldSeparator:
        return self.__separator

    @separator.setter
    def separator(self, value: FieldSeparator) -> None:
        self.__separator = value

    @property
    def start(self) -> "FieldStart":
        return self.__start

    @start.setter
    def start(self, value: "FieldStart") -> None:
        self.__start = value

    def update_dirty_locked(self) -> None:
        self.is_dirty = (
            self.__start.is_dirty
            or self.__end.is_dirty
            or (self.__separator is not None and self.__separator.is_dirty)
        )
        self.is_locked = (
            self.__start.is_locked
            or self.__end.is_locked
            or (self.__separator is not None and self.__separator.is_locked)
        )

    @staticmethod
    def validate_field_char(fieldChar: FieldChar, referenceFieldChar: FieldChar) -> None:
        if fieldChar.field_type != referenceFieldChar.field_type:
            raise FieldBundle.create_invalid_model_exception()