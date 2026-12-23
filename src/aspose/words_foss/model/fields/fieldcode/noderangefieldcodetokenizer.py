from __future__ import annotations
from aspose.words_foss.model.fields.fieldcode.noderangefieldcodetokenizer_partial_part_1 import NodeRangeFieldCodeTokenizer_partial_part_1

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.fields.fieldcode.ifieldcodetokenizer import IFieldCodeTokenizer
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields import fieldutil
    from aspose.foundation.collections import stackextension
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.fields.fieldcode.fieldargument import FieldArgument
    from aspose.words_foss.model.fields.nodes.fieldbundle import FieldBundle
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.model.fields.fieldcode.fieldcodetoken import FieldCodeToken
    from aspose.words_foss.model.fields.hiddenattributecache import HiddenAttributeCache
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.nodes.navigation.nodeenumerator import NodeEnumerator
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    fieldutil = _lazy_import(globals(), 'fieldutil', 'aspose.words_foss.model.fields', 'fieldutil')
    stackextension = _lazy_import(globals(), 'stackextension', 'aspose.foundation.collections', 'stackextension')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    FieldArgument = _lazy_import(globals(), 'FieldArgument', 'aspose.words_foss.model.fields.fieldcode.fieldargument', 'FieldArgument')
    FieldBundle = _lazy_import(globals(), 'FieldBundle', 'aspose.words_foss.model.fields.nodes.fieldbundle', 'FieldBundle')
    FieldChar = _lazy_import(globals(), 'FieldChar', 'aspose.words_foss.model.fields.nodes.fieldchar', 'FieldChar')
    FieldCodeToken = _lazy_import(globals(), 'FieldCodeToken', 'aspose.words_foss.model.fields.fieldcode.fieldcodetoken', 'FieldCodeToken')
    HiddenAttributeCache = _lazy_import(globals(), 'HiddenAttributeCache', 'aspose.words_foss.model.fields.hiddenattributecache', 'HiddenAttributeCache')
    Inline = _lazy_import(globals(), 'Inline', 'aspose.words_foss.model.text.inline', 'Inline')
    NodeEnumerator = _lazy_import(globals(), 'NodeEnumerator', 'aspose.words_foss.model.nodes.navigation.nodeenumerator', 'NodeEnumerator')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.nodes.node import Node


class NodeRangeFieldCodeTokenizer(NodeRangeFieldCodeTokenizer_partial_part_1, IFieldCodeTokenizer):
    class IExternalObjectInteractionStrategy(ABC):
        @property
        @abstractmethod
        def is_in_double_quotes(self) -> bool:
            raise NotImplementedError

        @abstractmethod
        def notify_child_field_encountered(self, tokenizer: NodeRangeFieldCodeTokenizer) -> None:
            raise NotImplementedError

    class FieldArgumentInteractionStrategy(IExternalObjectInteractionStrategy):
        def __init__(self, argument: FieldArgument) -> None:
            self.__argument: FieldArgument = argument

        @property
        def is_in_double_quotes(self) -> bool:
            return self.__argument.is_in_double_quotes

        def notify_child_field_encountered(self, tokenizer: NodeRangeFieldCodeTokenizer) -> None:
            # Do nothing.
            pass

    class FieldInteractionStrategy(IExternalObjectInteractionStrategy):
        def __init__(self, field: Field) -> None:
            self.__field: Field = field

        @property
        def is_in_double_quotes(self) -> bool:
            return self.__field.is_updating and self.__field.update_context.is_in_double_quotes

        def notify_child_field_encountered(self, tokenizer: NodeRangeFieldCodeTokenizer) -> None:
            if self.__field.is_updating:
                self.__field.update_context.notify_child_field_encountered(
                    tokenizer._NodeRangeFieldCodeTokenizer__top_level_child_field_start,
                    tokenizer._NodeRangeFieldCodeTokenizer__top_level_child_field_separator,
                    tokenizer.current_node)

    @overload
    def __init__(self, field: Field, /) -> None: ...
    @overload
    def __init__(self, field: Field, moveToFirstToken: bool, /) -> None: ...
    @overload
    def __init__(self, argument: FieldArgument, moveToFirstToken: bool, /) -> None: ...
    @overload
    def __init__(self, fieldStart: FieldStart, fieldCodeEnd: FieldChar, moveToFirstToken: bool, /) -> None: ...
    def __init__(self, field: Field | FieldArgument | FieldStart, moveToFirstToken: bool | FieldChar = ..., moveToFirstToken_3: bool = ..., /) -> None:
        self.__allow_hidden_text: bool = False
        self.__external_object_interaction_strategy: NodeRangeFieldCodeTokenizer.IExternalObjectInteractionStrategy | None = None
        self.__node_enumerator: NodeEnumerator | None = None
        self.__lock_count: int = 0
        self.__child_field_nesting_level: int = 0
        self.__top_level_child_field_start: Node | None = None
        self.__top_level_child_field_separator: Node | None = None
        self.__hidden_attribute_cache: HiddenAttributeCache | None = None
        self.__field_starts: list[FieldStart] = []
        self.__current_token: FieldCodeToken = FieldCodeToken(0)
        self.__is_eof: bool = False

        if moveToFirstToken_3 is not ...:
            # (fieldStart, fieldCodeEnd, moveToFirstToken)
            field_start = field
            field_code_end = moveToFirstToken
            move_to_first_token = moveToFirstToken_3

            # This should be placed here because of Java.
            self.__external_object_interaction_strategy = None

            self.initialize(field_start, NodeRange(field_start, False, field_code_end, False), move_to_first_token, None)
        elif isinstance(field, FieldArgument):
            # (argument, moveToFirstToken)
            argument = field
            move_to_first_token = False if moveToFirstToken is ... else moveToFirstToken


            # This should be placed here because of Java.
            self.__external_object_interaction_strategy = NodeRangeFieldCodeTokenizer.FieldArgumentInteractionStrategy(argument)

            self.initialize(
                argument.field.start,
                argument.range,
                move_to_first_token,
                argument.field.updater.hidden_attribute_cache if argument.field.is_updating else None)

            # If the argument refers to a standalone field, then its range corresponds to the field result.
            # So we need to set the tokenizer's state as if it encountered a field separator at this point.
            if argument.is_single_field_result:
                self.__child_field_nesting_level += 1
        else:
            # (field) or (field, moveToFirstToken)
            move_to_first_token = False if moveToFirstToken is ... else moveToFirstToken

            # This should be placed here because of Java.
            self.__external_object_interaction_strategy = NodeRangeFieldCodeTokenizer.FieldInteractionStrategy(field)

            self.initialize(
                field.start,
                field.get_field_code_range(),
                move_to_first_token,
                field.updater.hidden_attribute_cache if field.is_updating else None)

    @property
    def current_node(self) -> Node:
        return self.__node_enumerator.current_node

    @property
    def current_token(self) -> FieldCodeToken:
        return self.__current_token

    @current_token.setter
    def current_token(self, value: FieldCodeToken) -> None:
        self.__current_token = value

    def initialize(self, fieldStart: FieldStart, range: NodeRange, moveToFirstToken: bool, hiddenAttributeCache: HiddenAttributeCache) -> None:
        self.__hidden_attribute_cache = (
            hiddenAttributeCache if hiddenAttributeCache is not None else HiddenAttributeCache())
        self.__allow_hidden_text = self.is_hidden(fieldStart)
        self.__node_enumerator = NodeEnumerator(range)
        if moveToFirstToken:
            self.move_to_next_token()

    @property
    def is_beyond_child_field(self) -> bool:
        return self.__child_field_nesting_level == 0

    def is_by_node(self) -> bool:
        if self.current_node is None:
            return False

        node_type = self.current_node.node_type
        return node_type in (
            NodeType.FieldStart,
            NodeType.FieldSeparator,
            NodeType.FieldEnd,
            NodeType.BookmarkStart,
            NodeType.BookmarkEnd,
            NodeType.CommentRangeStart,
            NodeType.CommentRangeEnd,
            NodeType.SmartTag,
            NodeType.StructuredDocumentTag,
        )

    @property
    def is_eof(self) -> bool:
        return self.__is_eof

    @is_eof.setter
    def is_eof(self, value: bool) -> None:
        self.__is_eof = value

    def is_hidden(self, inline: Inline) -> bool:
        return self.__hidden_attribute_cache.get_hidden_attribute(inline)

    @staticmethod
    def is_hidden_field(node: Node) -> bool:
        field_char = node
        return fieldutil.is_dead(field_char.field_type)

    def is_hidden_field_revision(self, fieldStart: FieldStart, fieldSeparator: FieldSeparator, fieldEnd: FieldEnd) -> bool:
        if fieldStart is None:
            return False

        # EV: Don't use the FieldChar.GetField method because of performance reasons.
        if self.is_hidden(fieldStart):
            return True

        if fieldEnd is None:

            field_bundle = FieldBundle()
            field_bundle.fill_field_bundle_one_way(fieldSeparator, True)
            fieldEnd = field_bundle.end


        if self.is_hidden(fieldEnd):
            return True

        return False

    @property
    def is_in_double_quotes(self) -> bool:
        return (self.__external_object_interaction_strategy is not None
                and self.__external_object_interaction_strategy.is_in_double_quotes)

    @property
    def is_in_top_level_child_field(self) -> bool:
        return self.__child_field_nesting_level == 1

    @property
    def is_locked(self) -> bool:
        return self.__lock_count > 0

    def move_to_next_node(self) -> bool:
        while True:
            if not self.__node_enumerator.move_to_next_node(True, self.is_by_node()):
                return False

            if self.__allow_hidden_text:
                return True

            if isinstance(self.current_node, FieldChar):
                return True

            inline_node = self.current_node if isinstance(self.current_node, Inline) else None
            if inline_node is None:
                return True

            if not self.is_hidden(inline_node):
                return True

    def move_to_next_token(self) -> bool:
        # WORDSNET-6971 Don't exit on grandchild fields.
        if (self.is_beyond_child_field
                and self.current_token == FieldCodeToken.ChildFieldSeparator
                and self.current_node.node_type == NodeType.FieldEnd):
            # We must return a field end token on a next demand for a field which result is forcibly
            # considered to be empty.
            self.current_token = FieldCodeToken.ChildFieldEnd
            return True

        # WORDSNET-13861 Tables are required to be enclosed in double quotes when used as IF arguments.
        # However, do not allow crash when encountering one.
        if (self.current_node is not None
                and self.current_node.node_type == NodeType.Table
                and not self.is_in_double_quotes):
            unquoted_table = self.current_node
        else:
            unquoted_table = None

        while True:
            if not self.move_to_next_node():
                self.is_eof = True
                return False
            if self.set_token_from_node(unquoted_table):
                break

        return True

    def on_child_field_encountered(self) -> None:
        if self.__external_object_interaction_strategy is not None:
            self.__external_object_interaction_strategy.notify_child_field_encountered(self)

    def set_token_from_field_char(self) -> bool:
        node_type = self.current_node.node_type
        if node_type == NodeType.FieldStart:
            self.__lock_count += 1
            self.__child_field_nesting_level += 1
            self.__field_starts.append(self.current_node)

            # WORDSNET-6971 Don't exit on grandchild fields.
            if self.is_in_top_level_child_field:
                self.__top_level_child_field_start = self.current_node
                self.current_token = FieldCodeToken.ChildFieldStart

                return not NodeRangeFieldCodeTokenizer.is_hidden_field(self.current_node)
        elif node_type == NodeType.FieldSeparator:
            if self.is_in_top_level_child_field:
                self.__top_level_child_field_separator = self.current_node

            field_separator = self.current_node

            # If a field result is invisible we must not unlock it on a separator reach.
            if fieldutil.is_field_result_invisible(field_separator):
                return False

            field_start = stackextension.top(self.__field_starts)
            if self.is_hidden_field_revision(field_start, field_separator, None):
                return False

            self.__lock_count -= 1

            # WORDSNET-6971 Don't exit on grandchild fields.
            if self.is_in_top_level_child_field:
                self.current_token = FieldCodeToken.ChildFieldSeparator

                return not NodeRangeFieldCodeTokenizer.is_hidden_field(self.current_node)
        elif node_type == NodeType.FieldEnd:
            if self.is_in_top_level_child_field:
                # Process encountered top level child field if needed.
                self.on_child_field_encountered()

                self.__top_level_child_field_start = None
                self.__top_level_child_field_separator = None

            self.__child_field_nesting_level -= 1

            field_start = self.__field_starts.pop() if len(self.__field_starts) > 0 else None
            field_end = self.current_node

            force_empty_result = (not field_end.has_separator
                                  or fieldutil.is_field_result_invisible(field_end)
                                  or self.is_hidden_field_revision(field_start, None, field_end))

            if force_empty_result:
                # If a field result is forced to be empty we must unlock it on this stage to designate its presence.
                self.__lock_count -= 1

            # WORDSNET-6971 Don't exit on grandchild fields.
            if self.is_beyond_child_field:
                # If a field result is forced to be empty then corresponding field separator token was not returned.
                # So return it here to specify that its position matches corresponding field end token's position.
                # This prevents the field result from being included to a parent field result.
                self.current_token = (FieldCodeToken.ChildFieldSeparator if force_empty_result
                                      else FieldCodeToken.ChildFieldEnd)

                return not NodeRangeFieldCodeTokenizer.is_hidden_field(self.current_node)
        else:
            raise ArgumentOutOfRangeException()

        return False

    def set_token_from_node(self, unquotedTable: Node) -> bool:
        # WORDSNET-20330 Don't set token from current node if it's child of unquoted table, but extract nested fields.
        is_child_of_unquoted_table = (unquotedTable is not None
                                      and self.current_node.is_ancestor_node(unquotedTable))

        if isinstance(self.current_node, FieldChar):
            return self.set_token_from_field_char() and not is_child_of_unquoted_table

        if is_child_of_unquoted_table:
            return False

        if self.is_locked:
            return False

        return self.set_token_from_non_field_char()

    def set_token_from_non_field_char(self) -> bool:
        node_type = self.current_node.node_type
        if node_type == NodeType.Run:
            run = self.current_node

            # Skip empty runs.
            if len(run.text) == 0:
                return False

            # Set the current text.
            self.current_token = FieldCodeToken.TextChar
        elif node_type == NodeType.Paragraph:
            self.current_token = FieldCodeToken.Paragraph
        elif node_type == NodeType.Section:
            self.current_token = FieldCodeToken.Section
        elif node_type in (
            NodeType.BookmarkStart,
            NodeType.BookmarkEnd,
            NodeType.CommentRangeStart,
            NodeType.CommentRangeEnd,
            NodeType.MoveFromRangeStart,
            NodeType.MoveFromRangeEnd,
            NodeType.MoveToRangeStart,
            NodeType.MoveToRangeEnd,
            NodeType.SmartTag,
            NodeType.StructuredDocumentTag,
            NodeType.FormField,
        ):
            # These should be skipped.
            return False
        else:
            self.current_token = FieldCodeToken.NonTextNode

        return True

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()
