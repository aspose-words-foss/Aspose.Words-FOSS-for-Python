from __future__ import annotations

from enum import IntEnum
from typing import overload

from aspose.words_foss.model.fields.fieldcode.fieldtokendecoder import FieldTokenDecoder
from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.fonts import fontutil
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.model.fields.fieldcharcounter import FieldCharCounter
    from aspose.words_foss.model.fields.fieldcode.fieldtokendecoderoptions import FieldTokenDecoderOptions
    from aspose.words_foss.generated.aspose_enumextensionsgenerator.aspose_enumextensionsgenerator_enumextensionsgenerator.fieldtokendecoderoptionsutil import with_trim_double_quotes
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    fontutil = _lazy_import(globals(), 'fontutil', 'aspose.foundation.fonts', 'fontutil')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    FieldChar = _lazy_import(globals(), 'FieldChar', 'aspose.words_foss.model.fields.nodes.fieldchar', 'FieldChar')
    FieldCharCounter = _lazy_import(globals(), 'FieldCharCounter', 'aspose.words_foss.model.fields.fieldcharcounter', 'FieldCharCounter')
    FieldTokenDecoderOptions = _lazy_import(globals(), 'FieldTokenDecoderOptions', 'aspose.words_foss.model.fields.fieldcode.fieldtokendecoderoptions', 'FieldTokenDecoderOptions')
    with_trim_double_quotes = _lazy_import(globals(), 'with_trim_double_quotes', 'aspose.words_foss.generated.aspose_enumextensionsgenerator.aspose_enumextensionsgenerator_enumextensionsgenerator.fieldtokendecoderoptionsutil', 'with_trim_double_quotes')


class FieldTokenDecoderNodeModifier(FieldTokenDecoder, INodeModifier):

    class DecodeRunTextResult(IntEnum):
        Decoded = 0
        EmptyText = 1
        NotRun = 2

        @classmethod
        def _missing_(cls, value):
            if not isinstance(value, int):
                return None
            member = int.__new__(cls, value)
            member._name_ = str(value)
            member._value_ = value
            return member

    @overload
    def __init__(self, tokenRange: NodeRange, /) -> None: ...
    @overload
    def __init__(self, tokenRange: NodeRange, trimDoubleQuotes: bool, /) -> None: ...
    @overload
    def __init__(self, tokenRange: NodeRange, options: FieldTokenDecoderOptions, /) -> None: ...
    def __init__(self, tokenRange: NodeRange, trimDoubleQuotes: bool | FieldTokenDecoderOptions = ..., /) -> None:
        if isinstance(trimDoubleQuotes, FieldTokenDecoderOptions):
            options = trimDoubleQuotes
        else:
            trim = True if trimDoubleQuotes is ... else trimDoubleQuotes
            options = with_trim_double_quotes(FieldTokenDecoderOptions.EscapeChars, trim)
        super().__init__(options)
        from aspose.words_foss.model.fields import fieldutil
        self.__field_char_counter: FieldCharCounter = FieldCharCounter(
            fieldutil.ends_with_field_end(tokenRange))
        self.__last_cell: Node = None

    @property
    def is_has_processed_content_locked(self) -> bool:
        return self.is_in_field_code

    @property
    def is_in_cell(self) -> bool:
        return self.__last_cell is not None

    @property
    def is_in_field_code(self) -> bool:
        return self.__field_char_counter.is_in_field_code

    def modify(self, referenceNode: Node, nodeToModify: Node, modifyChildren: bool, cloningListener: INodeCloningListener) -> Node:
        self.process_node(nodeToModify)

        # Reject the node if needed, but process it in a common way, as it may influence the internal state of the decoder.
        need_reject_node = not self.prepare_modify(referenceNode, nodeToModify)

        result = self.try_decode_run_text(nodeToModify, False)
        decode_result = FieldTokenDecoderNodeModifier.DecodeRunTextResult
        if result == decode_result.Decoded:
            # Do nothing.
            pass
        elif result == decode_result.EmptyText:
            need_reject_node = True
        elif result == decode_result.NotRun:
            # WORDSNET-20760 Previously modifyChildren only affected field char calculation and didn't actually modify child nodes.
            if nodeToModify.is_composite and modifyChildren:
                self.modify_child_nodes(nodeToModify, False)

            # Reset escaping if present.
            self.is_token_char_escaped = False
            self.on_content_processed(nodeToModify)
        else:
            raise ArgumentOutOfRangeException()

        return None if need_reject_node else nodeToModify

    def modify_child_nodes(self, nodeToModify: Node, processNode: bool) -> None:
        if processNode:
            self.process_node(nodeToModify)

        if nodeToModify.is_composite:
            composite: CompositeNode = nodeToModify
            child_node = composite.first_child
            while child_node is not None:
                self.modify_child_nodes(child_node, True)
                child_node = child_node.next_sibling
        else:
            # We don't really care about decode result here.
            self.try_decode_run_text(nodeToModify, True)

    @overload
    def on_content_processed(self, node: Node, /) -> None: ...
    @overload
    def on_content_processed(self) -> None: ...
    def on_content_processed(self, node: Node = ..., /) -> None:
        if node is ...:
            FieldTokenDecoder.on_content_processed(self)
            return

        # This check is redundant, but it allows to avoid cast below in most cases.
        if self.has_processed_content:
            return

        if isinstance(node, FieldChar):
            return

        FieldTokenDecoder.on_content_processed(self)

    def prepare_modify(self, referenceNode: Node, nodeToModify: Node) -> bool:
        return True

    def process_node(self, node: Node) -> None:
        self.__field_char_counter.visit_node(node)
        self.try_process_cell(node)

    def try_decode_run_text(self, node: Node, setIfEmpty: bool) -> FieldTokenDecoderNodeModifier.DecodeRunTextResult:
        if node.node_type != NodeType.Run:
            return FieldTokenDecoderNodeModifier.DecodeRunTextResult.NotRun

        run: Run = node

        # It looks like decode logic is similar when located in a field or in a table cell.
        decoded_text = self.decode_token_part(
            run.text,
            self.__field_char_counter.is_in_field or self.is_in_cell,
            fontutil.is_symbolic(run.font.name))
        is_empty = not decoded_text

        if not is_empty or setIfEmpty:
            run.text = decoded_text

        if is_empty:
            return FieldTokenDecoderNodeModifier.DecodeRunTextResult.EmptyText
        return FieldTokenDecoderNodeModifier.DecodeRunTextResult.Decoded

    def try_process_cell(self, node: Node) -> None:
        # No the best way of detecting if we are still in the same cell. However we don't have ability to track the end of the container
        # like when we use a visitor.
        if self.__last_cell is not None and not node.is_ancestor_node(self.__last_cell):
            self.__last_cell = None

        if node.node_type == NodeType.Cell:
            self.__last_cell = node
