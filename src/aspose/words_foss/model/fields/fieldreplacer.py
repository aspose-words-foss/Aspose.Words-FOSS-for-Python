from __future__ import annotations

from enum import IntEnum, IntFlag
from typing import TYPE_CHECKING, overload



from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.run import Run
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.fields.fieldcode import fieldcodeparser
    from aspose.words_foss.model.fields import fieldutil
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.fields.emptyfieldreplacelistener import EmptyFieldReplaceListener
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.nodes.manipulation.nodecopier import NodeCopier
    from aspose.words_foss.model.nodes.manipulation.nodejoinmode import NodeJoinMode
    from aspose.words_foss.model.nodes.manipulation.noderemover import NodeRemover
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    fieldcodeparser = _lazy_import(globals(), 'fieldcodeparser', 'aspose.words_foss.model.fields.fieldcode', 'fieldcodeparser')
    fieldutil = _lazy_import(globals(), 'fieldutil', 'aspose.words_foss.model.fields', 'fieldutil')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    EmptyFieldReplaceListener = _lazy_import(globals(), 'EmptyFieldReplaceListener', 'aspose.words_foss.model.fields.emptyfieldreplacelistener', 'EmptyFieldReplaceListener')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    Inline = _lazy_import(globals(), 'Inline', 'aspose.words_foss.model.text.inline', 'Inline')
    NodeCopier = _lazy_import(globals(), 'NodeCopier', 'aspose.words_foss.model.nodes.manipulation.nodecopier', 'NodeCopier')
    NodeJoinMode = _lazy_import(globals(), 'NodeJoinMode', 'aspose.words_foss.model.nodes.manipulation.nodejoinmode', 'NodeJoinMode')
    NodeRemover = _lazy_import(globals(), 'NodeRemover', 'aspose.words_foss.model.nodes.manipulation.noderemover', 'NodeRemover')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.ifieldreplacelistener import IFieldReplaceListener
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.runpr import RunPr


class FieldReplacer:
    class FieldCharSeparators(IntFlag):
        None_ = 0
        DoubleQuotes = 1
        LeadingWhiteSpace = 2
        TrailingWhiteSpace = 4

    class RemainingFieldPart(IntEnum):
        None_ = 0
        Result = 1

        @classmethod
        def _missing_(cls, value):
            if isinstance(value, int):
                pseudo = int.__new__(cls, value)
                pseudo._name_ = str(value)
                pseudo._value_ = value
                return pseudo
            return None

    @staticmethod
    def define_field_char_separators(field: Field, part: FieldReplacer.RemainingFieldPart) -> FieldReplacer.FieldCharSeparators:
        # At the moment this method works properly only for fields being updated, since we can not easily determine
        # whether the field is a part of a parent field's code as well as whether it is double quoted, when it is not
        # being updated (or is being updated selectively). But let's leave it as is until any related client request.
        if not field.is_updating:
            return FieldReplacer.FieldCharSeparators.None_

        # If the field is located in a place where it can be safely replaced (i.e. it is topmost, or double quoted, or
        # a part of another field's result), do not separate it.
        if field.update_context.is_safe_replacing_possible:
            return FieldReplacer.FieldCharSeparators.None_

        # If the field is a part of a parent formula field's code, then its result must not be enclosed in double quotes.
        # Moreover, in this case the field is surrounded by operator symbols which act like separators themselves,
        # so we do not need to add extra whitespaces either.
        if field.update_context.parent_context.field.type_ == FieldType.FieldFormula:
            return FieldReplacer.FieldCharSeparators.None_

        # If the field is to be completely removed (which is equal to it to be replaced with an empty result),
        # then it should be enclosed in double quotes.
        if part == FieldReplacer.RemainingFieldPart.None_:
            return FieldReplacer.FieldCharSeparators.DoubleQuotes

        # If the field is to be replaced with an empty or multi-word (i.e. containing whitespaces) result,
        # then it should be enclosed in double quotes.
        field_result = field.result
        if not stringutil.has_chars(field_result) or stringutil.contains_any_whitespaces(field_result):
            return FieldReplacer.FieldCharSeparators.DoubleQuotes

        # If the field's result is to be joined with other parent field's code tokens, separate it with whitespaces.
        separators = FieldReplacer.FieldCharSeparators.None_
        if not FieldReplacer.is_separate_field_boundary(field.start):
            separators |= FieldReplacer.FieldCharSeparators.LeadingWhiteSpace

        if not FieldReplacer.is_separate_field_boundary(field.end):
            separators |= FieldReplacer.FieldCharSeparators.TrailingWhiteSpace

        return separators

    @staticmethod
    def get_field_char_after_separator(field: Field, part: FieldReplacer.RemainingFieldPart, separators: FieldReplacer.FieldCharSeparators) -> Inline:
        if part == FieldReplacer.RemainingFieldPart.None_:
            return field.start if FieldReplacer.has_leading_field_char_separator(separators) else None
        elif part == FieldReplacer.RemainingFieldPart.Result:
            return field.end if FieldReplacer.has_trailing_field_char_separator(separators) else None
        else:
            raise ArgumentOutOfRangeException("part")

    @staticmethod
    def get_field_char_before_separator(field: Field, part: FieldReplacer.RemainingFieldPart, separators: FieldReplacer.FieldCharSeparators) -> Inline:
        if part == FieldReplacer.RemainingFieldPart.None_:
            return field.end if FieldReplacer.has_trailing_field_char_separator(separators) else None
        elif part == FieldReplacer.RemainingFieldPart.Result:
            return field.separator if FieldReplacer.has_leading_field_char_separator(separators) else None
        else:
            raise ArgumentOutOfRangeException("part")

    @staticmethod
    def get_field_char_separator_run_pr(fieldChar: Inline, sibling: Node) -> RunPr:
        inline = sibling if isinstance(sibling, Inline) else fieldChar
        return attrcollectionextension.clone(inline.run_pr)

    @staticmethod
    def get_field_char_separator_text(separators: FieldReplacer.FieldCharSeparators) -> str:
        if FieldReplacer.is_double_quotes(separators):
            return "\""

        if FieldReplacer.has_leading_white_space(separators) or FieldReplacer.has_trailing_white_space(separators):
            return controlchar.Space

        raise ArgumentOutOfRangeException("separators")

    @staticmethod
    def has_leading_field_char_separator(separators: FieldReplacer.FieldCharSeparators) -> bool:
        return FieldReplacer.is_double_quotes(separators) or FieldReplacer.has_leading_white_space(separators)

    @staticmethod
    def has_leading_white_space(separators: FieldReplacer.FieldCharSeparators) -> bool:
        return (separators & FieldReplacer.FieldCharSeparators.LeadingWhiteSpace) != 0

    @staticmethod
    def has_trailing_field_char_separator(separators: FieldReplacer.FieldCharSeparators) -> bool:
        return FieldReplacer.is_double_quotes(separators) or FieldReplacer.has_trailing_white_space(separators)

    @staticmethod
    def has_trailing_white_space(separators: FieldReplacer.FieldCharSeparators) -> bool:
        return (separators & FieldReplacer.FieldCharSeparators.TrailingWhiteSpace) != 0

    @staticmethod
    def insert_separator(fieldChar: Inline, separators: FieldReplacer.FieldCharSeparators, isAfter: bool) -> None:
        if fieldChar is None:
            return

        separator_text = FieldReplacer.get_field_char_separator_text(separators)
        separator_run_pr = FieldReplacer.get_field_char_separator_run_pr(fieldChar, fieldChar.get_nearest_sibling(isAfter))
        separator_run = Run(fieldChar.document, separator_text, separator_run_pr)

        fieldChar.parent_node.insert(separator_run, fieldChar, isAfter)

    @staticmethod
    def is_double_quotes(separators: FieldReplacer.FieldCharSeparators) -> bool:
        return separators == FieldReplacer.FieldCharSeparators.DoubleQuotes

    @staticmethod
    def is_separate_field_boundary(boundary: Node) -> bool:
        # Go forward from an end boundary, go backward from a start boundary.
        is_forward = boundary.node_type == NodeType.FieldEnd

        node = boundary.get_nearest_sibling(is_forward)
        while node is not None:
            # Skip zero-length nodes.
            if not nodeutil.is_zln(node):
                node_type = node.node_type
                if node_type == NodeType.Run:
                    text = node.get_text()

                    # Skip empty runs.
                    if stringutil.has_chars(text):
                        # Check the first or the last character of the run depending on the movement direction.
                        char_index_to_check = 0 if is_forward else (len(text) - 1)
                        char_to_check = text[char_index_to_check]

                        # Only double quote and whitespace characters are usually considered as field code token separators.
                        is_white_space = char_to_check.isspace() and char_to_check not in "\x1c\x1d\x1e\x1f"
                        return fieldcodeparser.FieldCodeParser.is_double_quote(char_to_check) or is_white_space
                elif node_type in (NodeType.FieldStart, NodeType.FieldSeparator, NodeType.FieldEnd):
                    # Other fields' boundary nodes are considered as field code token separators either.
                    return True
                else:
                    # Other nodes are considered as parts of field code tokens.
                    return False

            node = node.get_nearest_sibling(is_forward)

        # If we have reached a parent paragraph boundary, this means that the specified field boundary is separated
        # by a paragraph break.
        return True

    @staticmethod
    def notify_updater_if_needed(field: Field, isFieldResultRemoved: bool) -> None:
        if field.is_updating:
            field.updater.notify_field_replaced(field, isFieldResultRemoved)

    @staticmethod
    def remove(field: Field) -> Node:
        if field.is_removed:
            return None

        FieldReplacer.separate_field_chars_if_needed(field, FieldReplacer.RemainingFieldPart.None_)

        # We can obtain a proper reference node only after the possible separation above is done.
        # Field start is used because of NodeJoinMode.JoinToPreviousSibling.
        ref_node = field.end.next_sibling
        if ref_node is None:
            ref_node = field.start.parent_paragraph

        NodeRemover.remove(field.start, field.end)

        FieldReplacer.notify_updater_if_needed(field, True)

        return ref_node

    @staticmethod
    def remove_field_code(field: Field, listener: IFieldReplaceListener, joinMode: NodeJoinMode) -> None:
        listener.before_replace_with_result()

        FieldReplacer.separate_field_chars_if_needed(field, FieldReplacer.RemainingFieldPart.Result)

        # Remove field start, field code and field separator.
        NodeRemover.remove(field.start, True, field.separator, True, joinMode)
        # Remove field end.
        field.end.remove()

        FieldReplacer.notify_updater_if_needed(field, False)

    @overload
    @staticmethod
    def replace_with_result(field: Field, /) -> None: ...
    @overload
    @staticmethod
    def replace_with_result(field: Field, listener: IFieldReplaceListener, joinMode: NodeJoinMode, /) -> None: ...
    @staticmethod
    def replace_with_result(field: Field, listener: IFieldReplaceListener = ..., joinMode: NodeJoinMode = ..., /) -> None:
        if listener is ...:
            listener = EmptyFieldReplaceListener.Instance
        if joinMode is ...:
            joinMode = NodeJoinMode.JoinToPreviousSibling

        if field.is_removed:
            return

        if fieldutil.is_field_result_invisible(field):
            # Completely remove the field if its result is preserved from being viewed
            # after all of the dependent fields are updated.
            if field.is_updating and fieldutil.produces_bookmark_as_result(field.type_):
                field.updater.defer_remove(field)
            else:
                FieldReplacer.remove(field)
        else:
            fake_result = field.get_fake_result()

            has_fake_result = (fake_result is not None) and not fake_result.is_void and not fake_result.is_empty

            if not field.has_separator and not has_fake_result:
                # No result - remove the field completely.
                FieldReplacer.remove(field)
            else:
                if has_fake_result:
                    field.remove_field_result()
                    field.ensure_separator(True)
                    NodeCopier.copy(fake_result, field.end)

                FieldReplacer.remove_field_code(field, listener, joinMode)

    @staticmethod
    def separate_field_chars_if_needed(field: Field, part: FieldReplacer.RemainingFieldPart) -> None:
        separators = FieldReplacer.define_field_char_separators(field, part)
        if separators == FieldReplacer.FieldCharSeparators.None_:
            return

        field_char_before_separator = FieldReplacer.get_field_char_before_separator(field, part, separators)
        FieldReplacer.insert_separator(field_char_before_separator, separators, True)

        field_char_after_separator = FieldReplacer.get_field_char_after_separator(field, part, separators)
        FieldReplacer.insert_separator(field_char_after_separator, separators, False)