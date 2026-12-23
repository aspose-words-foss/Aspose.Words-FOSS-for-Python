from __future__ import annotations
from typing import overload

from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
from aspose.words_foss.model.nodes.navigation.nodetraverser import NodeTraverser
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import stackextension
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.sections.headerfooter import HeaderFooter
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.nodes.nodeutil import are_nodes_in_same_story
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    stackextension = _lazy_import(globals(), 'stackextension', 'aspose.foundation.collections', 'stackextension')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    are_nodes_in_same_story = _lazy_import(globals(), 'are_nodes_in_same_story', 'aspose.words_foss.model.nodes.nodeutil', 'are_nodes_in_same_story')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class FieldExtractor(DocumentVisitor):
    @overload
    def __init__(self, *fieldTypes: FieldType) -> None: ...
    @overload
    def __init__(self) -> None: ...
    def __init__(self, *fieldTypes: FieldType) -> None:
        super().__init__()
        self.__field_chars_stack: list[FieldChar] = []
        self.__field_types: list[FieldType] = list(fieldTypes)
        self.__extract_all_fields: bool = len(fieldTypes) == 0
        self.__current_field_start: 'FieldStart' = None
        self.__current_field_separator: FieldSeparator = None
        self.__current_field_end: FieldEnd = None
        self.__current_field: Field = None
        self.__last_field_chars_stack: list[FieldChar] = []
        self.__last_field_start: 'FieldStart' = None
        self.__last_field_separator: FieldSeparator = None
        self.__last_field_end: FieldEnd = None
        self.__last_field: Field = None

    @property
    def current_field(self) -> Field:

        # Do not create an instance of a field until it is really needed.
        if self.__current_field is None:
            from aspose.words_foss.model.fields import fieldfactory

            self.__current_field = fieldfactory.create_field(
                self.__current_field_start,
                self.__current_field_separator,
                self.__current_field_end,
            )
        return self.__current_field

    @property
    def current_field_type(self) -> FieldType:
        return self.__current_field_start.field_type

    @overload
    def extract(self, node: Node, /) -> None: ...
    @overload
    def extract(self, nodes: list[Node], /) -> None: ...
    @overload
    def extract(self, range: NodeRange, /) -> None: ...
    def extract(self, node: Node | list[Node] | NodeRange, /) -> None:
        if isinstance(node, NodeRange):
            with FieldExtractor.NodeRangeFieldExtractHelper(node, self) as helper:
                helper.extract()
        elif isinstance(node, list):
            for item in node:
                self.extract(item)
        else:
            node.accept(self)

    @overload
    @staticmethod
    def extract_to_collection(node: Node, /) -> list[Field]: ...
    @overload
    @staticmethod
    def extract_to_collection(range: NodeRange, /) -> list[Field]: ...
    @overload
    @staticmethod
    def extract_to_collection(node: Node, isDeep: bool, /) -> list[Field]: ...
    @overload
    @staticmethod
    def extract_to_collection(node: Node, isDeep: bool, /, *fieldTypes: FieldType) -> list[Field]: ...
    @overload
    @staticmethod
    def extract_to_collection(range: NodeRange, isDeep: bool, /, *fieldTypes: FieldType) -> list[Field]: ...
    @overload
    @staticmethod
    def extract_to_collection(nodes: list[Node], isDeep: bool, /) -> list[Field]: ...
    @overload
    @staticmethod
    def extract_to_collection(nodes: list[Node], isDeep: bool, /, *fieldTypes: FieldType) -> list[Field]: ...
    @staticmethod
    def extract_to_collection(node: Node | NodeRange | list[Node], isDeep: bool = ..., /, *fieldTypes: FieldType) -> list[Field]:
        from aspose.words_foss.model.fields.fieldextractortocollection import FieldExtractorToCollection

        if isDeep is ...:
            isDeep = True
        extractor = FieldExtractorToCollection(isDeep, *fieldTypes)
        extractor.extract(node)
        return extractor.fields

    @staticmethod
    def extract_to_hashtable(node: Node) -> dict[Node, Field]:
        from aspose.words_foss.model.fields.fieldextractortohashtable import FieldExtractorToHashtable

        extractor = FieldExtractorToHashtable()
        extractor.extract(node)
        return extractor.fields

    def is_extract_needed(self, fieldStart: 'FieldStart', fieldSeparator: FieldSeparator, fieldEnd: FieldEnd) -> bool:
        # WORDSNET-12253 Ignore fields which contain deleted chars.
        if fieldStart.is_delete_revision or fieldEnd.is_delete_revision:
            return False

        # Ignore fields which occupy multiple stories.
        if not are_nodes_in_same_story(fieldStart, fieldEnd):
            return False

        if fieldSeparator is not None and not are_nodes_in_same_story(fieldStart, fieldSeparator):
            return False

        return self.__extract_all_fields or (fieldStart.field_type in self.__field_types)

    @property
    def is_in_field(self) -> bool:
        return len(self.__field_chars_stack) > 0

    @property
    def is_in_field_code(self) -> bool:
        if not self.is_in_field:
            return False
        return self.__field_chars_stack[-1].node_type == NodeType.FieldStart

    @property
    def is_in_field_result(self) -> bool:
        if not self.is_in_field:
            return False
        return self.__field_chars_stack[-1].node_type == NodeType.FieldSeparator

    def on_field_extracted(self) -> None:
        raise NotImplementedError

    @property
    def parent_field_separator(self) -> FieldSeparator:
        return self.__field_chars_stack[-1]

    @property
    def parent_field_start(self) -> 'FieldStart':
        return self.__field_chars_stack[-1]

    def visit_field_end(self, fieldEnd: FieldEnd) -> VisitorAction:
        from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart

        if not fieldEnd.is_visitor_acceptable(self):
            return VisitorAction.Continue

        # WORDSNET-23717 FieldSeparator can be removed from the model. Don't throw.
        field_separator = stackextension.pop_if_instance_of(self.__field_chars_stack, FieldSeparator)
        if field_separator is not None and field_separator.is_delete_revision:
            field_separator = None

        # WORDSNET-23717 FieldStart can be removed from the model. Don't throw.
        field_start = stackextension.pop_if_instance_of(self.__field_chars_stack, FieldStart)
        if field_start is None:
            # Ignore the orphan field end.
            return VisitorAction.Continue

        # Note, that we still push to stack and pop from stack field chars which corresponding fields
        # are not to be extracted, to make is_in_field property work properly.
        if not self.is_extract_needed(field_start, field_separator, fieldEnd):
            return VisitorAction.Continue

        # Innermost fields are added before the outermost ones. Do not change this.
        self.__current_field_start = field_start
        self.__current_field_separator = field_separator
        self.__current_field_end = fieldEnd

        self.on_field_extracted()

        self.__current_field_start = None
        self.__current_field_separator = None
        self.__current_field_end = None
        self.__current_field = None

        return VisitorAction.Continue

    def visit_field_separator(self, fieldSeparator: FieldSeparator) -> VisitorAction:
        if fieldSeparator.is_visitor_acceptable(self):
            self.__field_chars_stack.append(fieldSeparator)

        return VisitorAction.Continue

    def visit_field_start(self, fieldStart: 'FieldStart') -> VisitorAction:
        if fieldStart.is_visitor_acceptable(self):
            self.__field_chars_stack.append(fieldStart)

        return VisitorAction.Continue

    def visit_header_footer_end(self, headerFooter: HeaderFooter) -> VisitorAction:
        self.__current_field_start = self.__last_field_start
        self.__current_field_separator = self.__last_field_separator
        self.__current_field_end = self.__last_field_end
        self.__current_field = self.__last_field
        self.__field_chars_stack = self.__last_field_chars_stack

        return VisitorAction.Continue

    def visit_header_footer_start(self, headerFooter: HeaderFooter) -> VisitorAction:
        # WORDSNET-11428 Fields within header/footer should be not extracted as child of body field,
        # when it occupied several sections.
        self.__last_field_start = self.__current_field_start
        self.__last_field_separator = self.__current_field_separator
        self.__last_field_end = self.__current_field_end
        self.__last_field = self.__current_field
        self.__last_field_chars_stack = self.__field_chars_stack

        self.__current_field_start = None
        self.__current_field_separator = None
        self.__current_field_end = None
        self.__current_field = None
        self.__field_chars_stack = []

        return VisitorAction.Continue

    class NodeRangeFieldExtractHelper(NodeTraverser):
        def __init__(self, range: NodeRange, fieldExtractor: 'FieldExtractor') -> None:
            super().__init__(range)
            self.__field_extractor: 'FieldExtractor' = fieldExtractor

        def extract(self) -> None:
            self.traverse()

        def on_middle_node_ancestor(self) -> None:
            self.__field_extractor.extract(self.current_node)

        def on_non_composite_node(self) -> None:
            self.__field_extractor.extract(self.current_node)