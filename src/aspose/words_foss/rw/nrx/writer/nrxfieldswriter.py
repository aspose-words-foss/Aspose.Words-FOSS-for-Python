from __future__ import annotations

from typing import overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import uriutil
    from aspose.foundation.collections import stackextension
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.model.fields.fieldcode.fieldcodehyperlink import FieldCodeHyperlink
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.revisions.itrackablenode import ITrackableNode
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
else:
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    stackextension = _lazy_import(globals(), 'stackextension', 'aspose.foundation.collections', 'stackextension')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    FieldChar = _lazy_import(globals(), 'FieldChar', 'aspose.words_foss.model.fields.nodes.fieldchar', 'FieldChar')
    FieldCodeHyperlink = _lazy_import(globals(), 'FieldCodeHyperlink', 'aspose.words_foss.model.fields.fieldcode.fieldcodehyperlink', 'FieldCodeHyperlink')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    ITrackableNode = _lazy_import(globals(), 'ITrackableNode', 'aspose.words_foss.model.revisions.itrackablenode', 'ITrackableNode')
    ShapeBase = _lazy_import(globals(), 'ShapeBase', 'aspose.words_foss.model.drawing.shapebase', 'ShapeBase')


class NrxFieldsWriter:
    def __init__(self) -> None:
        self.__field_chars_stack: list[FieldChar] = []
        self.__field_start_count_stack: list[int] = []

    def can_write_as_hyperlink(self, fieldChar: FieldChar) -> bool:

        field = fieldChar.get_field()
        # All field parts should have same parent.
        if (field.start.parent_node is not field.separator.parent_node) or (
            field.start.parent_node is not field.end.parent_node
        ):
            return False

        if field.start.run_pr.has_revisions:
            return False

        field_code = FieldCodeHyperlink.parse(field.get_field_code())

        if uriutil.is_sub_address_only(field_code.address):
            return False

        if NrxFieldsWriter.has_nested_field(field):
            return False

        # Field code containing revision cannot be written as hyperlink element.
        if NrxFieldsWriter.has_field_code_revision(field):
            return False

        return True

    @property
    def field_start_count(self) -> int:
        if len(self.__field_start_count_stack) > 0:
            return self.__field_start_count_stack[-1]
        return 0

    @field_start_count.setter
    def field_start_count(self, value: int) -> None:
        # Replace current amount of field beginnings.
        if len(self.__field_start_count_stack) > 0:
            self.__field_start_count_stack.pop()

        self.__field_start_count_stack.append(value)

    @staticmethod
    def has_field_code_revision(field: Field) -> bool:
        field_code_range = field.get_field_code_range()
        for node in field_code_range:
            trackable = node if isinstance(node, ITrackableNode) else None
            if trackable is None:
                continue

            if trackable.delete_revision is not None or trackable.insert_revision is not None:
                return True

        return False

    @staticmethod
    def has_nested_field(field: Field) -> bool:
        field_code_range = field.get_field_code_range()
        for node in field_code_range:
            if isinstance(node, FieldChar):
                return True

        return False

    @staticmethod
    def is_hyperlink(fieldChar: FieldChar) -> bool:
        return fieldChar.field_type == FieldType.FieldHyperlink

    @property
    def is_inside_field(self) -> bool:
        return len(self.__field_chars_stack) > 0

    @property
    def is_inside_field_code(self) -> bool:
        return self.field_start_count != 0

    @staticmethod
    def is_single_shape_result(hyperlinkField: Field) -> bool:
        last_child = hyperlinkField.end.previous_sibling

        return isinstance(last_child, ShapeBase) and last_child.previous_sibling is hyperlinkField.separator

    def pop_field_start_counter(self) -> None:
        if len(self.__field_start_count_stack) == 0:
            raise InvalidOperationException("Stack empty.")
        self.__field_start_count_stack.pop()

    def push_field_start_counter(self) -> None:
        self.__field_start_count_stack.append(0)

    @property
    def skip_this_inline(self) -> bool:
        # WORDSNET-21886 Do not skip display text for nested hyperlinks.
        return (
            self.is_inside_field_code
            and NrxFieldsWriter.is_hyperlink(self.top_field_char)
            and self.can_write_as_hyperlink(self.top_field_char)
            and self.top_field_char.node_type == NodeType.FieldStart
        )

    @property
    def top_field_char(self) -> FieldChar:
        return stackextension.top(self.__field_chars_stack)

    def write_field(self, fieldChar: FieldChar, fldCharName: str) -> None:
        raise NotImplementedError

    def write_fld_char(self, fieldChar: FieldChar) -> None:
        # WORDSNET-22185 Skip field chars in a hyperlink field code.
        if self.skip_this_inline and (self.top_field_char is not fieldChar.get_field().start):
            return

        if fieldChar.node_type == NodeType.FieldStart:
            fld_char_name = "begin"

            self.__field_chars_stack.append(fieldChar)
            self.field_start_count += 1
        elif fieldChar.node_type == NodeType.FieldSeparator:
            fld_char_name = "separate"

            # Substitute FieldStart with FieldSeparator.
            # We do not check here if it was actually FieldStart that was popped. It should be FieldStart in a
            # valid document. And if the document is invalid, it is not our responsibility to validate it.
            if len(self.__field_chars_stack) == 0:
                raise InvalidOperationException("Stack empty.")
            self.__field_chars_stack.pop()
            self.__field_chars_stack.append(fieldChar)

            self.field_start_count -= 1
        elif fieldChar.node_type == NodeType.FieldEnd:
            fld_char_name = "end"

            if len(self.__field_chars_stack) == 0:
                raise InvalidOperationException("Stack empty.")
            if self.__field_chars_stack.pop().node_type == NodeType.FieldStart:
                self.field_start_count -= 1
        else:
            raise InvalidOperationException("Field delimiter expected.")

        if NrxFieldsWriter.is_hyperlink(fieldChar) and self.can_write_as_hyperlink(fieldChar):
            # If shape is only child we assume link is written as shape property.
            if not NrxFieldsWriter.is_single_shape_result(fieldChar.get_field()):
                self.write_hyperlink(fieldChar)
        else:
            self.write_field(fieldChar, fld_char_name)

    def write_hyperlink(self, fieldChar: FieldChar) -> None:
        if fieldChar.node_type == NodeType.FieldStart:
            field_code = FieldCodeHyperlink.parse(fieldChar.get_field().get_field_code())

            self.write_hyperlink_start(
                field_code.address,
                field_code.sub_address,
                field_code.target,
                field_code.screen_tip,
                field_code.doc_location,
                not field_code.no_history,
            )
        elif fieldChar.node_type == NodeType.FieldSeparator:
            pass
        elif fieldChar.node_type == NodeType.FieldEnd:
            self.write_hyperlink_end()
        else:
            raise InvalidOperationException("Unknown field char occurred.")

    def write_hyperlink_end(self) -> None:
        raise NotImplementedError

    @overload
    def write_hyperlink_start(self, shape: Shape, /) -> None: ...
    @overload
    def write_hyperlink_start(self, dest: str, bookmark: str, target: str, screenTip: str, docLocation: str, history: bool, /) -> None: ...
    def write_hyperlink_start(self, shape: Shape | str, bookmark: str = ..., target: str = ..., screenTip: str = ..., docLocation: str = ..., history: bool = ..., /) -> None:
        if isinstance(shape, Shape):
            self.write_hyperlink_start(
                shape.hyperlink_address,
                shape.hyperlink_sub_address,
                shape.target,
                shape.screen_tip,
                None,
                True,
            )
            return

        # The six-argument form is abstract: a subclass supplies it.
        raise NotImplementedError