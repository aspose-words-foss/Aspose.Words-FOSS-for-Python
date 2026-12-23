from __future__ import annotations

from enum import IntEnum
from typing import overload

from aspose.words_foss.model.sections.body import Body
from aspose.words_foss.model.nodes.compositenode import CompositeNode
from aspose.words_foss.model.fields.fields.linksandreferences.fieldquoteupdater_partial_part_1 import FieldQuoteUpdater_partial_part_1
from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.sections.section import Section
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import dictionaryextension
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields import fieldutil
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.manipulation.nodecopier import NodeCopier
    from aspose.words_foss.model.nodes.manipulation.nodecopieroptions import NodeCopierOptions
    from aspose.words_foss.model.nodes.navigation.nodefinder import NodeFinder
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.math.officemath import OfficeMath
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    fieldutil = _lazy_import(globals(), 'fieldutil', 'aspose.words_foss.model.fields', 'fieldutil')
    IInline = _lazy_import(globals(), 'IInline', 'aspose.words_foss.model.text.iinline', 'IInline')
    NodeCopier = _lazy_import(globals(), 'NodeCopier', 'aspose.words_foss.model.nodes.manipulation.nodecopier', 'NodeCopier')
    NodeCopierOptions = _lazy_import(globals(), 'NodeCopierOptions', 'aspose.words_foss.model.nodes.manipulation.nodecopieroptions', 'NodeCopierOptions')
    NodeFinder = _lazy_import(globals(), 'NodeFinder', 'aspose.words_foss.model.nodes.navigation.nodefinder', 'NodeFinder')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    OfficeMath = _lazy_import(globals(), 'OfficeMath', 'aspose.words_foss.model.math.officemath', 'OfficeMath')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class FieldQuoteUpdater(FieldQuoteUpdater_partial_part_1):
    __hex_prefix: str = "0x"

    class ExtractResult(IntEnum):
        Extracted = 0
        Skipped = 1
        ErrorDigitExpected = 2
        ErrorInvalidHexDigit = 3
        ErrorParagraphBreakChar = 4

        @classmethod
        def _missing_(cls, value):
            if not isinstance(value, int):
                return None
            pseudo = int.__new__(cls, value)
            pseudo._name_ = str(value)
            pseudo._value_ = value
            return pseudo

    class CharHolder:
        def __init__(self) -> None:
            self.value = '\0'

        @property
        def value(self) -> str:
            return self.__value

        @value.setter
        def value(self, value: str) -> None:
            self.__value = value

    class ResultBuilder(INodeCloningListener):
        def __init__(self, document: DocumentBase, startParentParagraph: Paragraph) -> None:
            self.__source_to_result_dictionary: dict[Node, Node] = {}
            self.__result_to_source_dictionary: dict[Node, Node] = {}
            self.is_empty = True
            run = Run(document)
            paragraph = startParentParagraph.clone(False)
            body = Body(document)
            section = Section(document)

            self.__document: DocumentBase = document
            self.__root: FieldQuoteUpdater.ShadowDocument = FieldQuoteUpdater.ShadowDocument(document)
            self.__root.append_child(section)
            section.append_child(body)
            body.append_child(paragraph)
            paragraph.append_child(run)
            self.__ref_node: Run = run

        @overload
        def append(self, run: Node, /) -> None: ...
        @overload
        def append(self, range: NodeRange, /) -> None: ...
        def append(self, run: Node | NodeRange, /) -> None:
            if isinstance(run, NodeRange):
                self.is_empty = False
                if self.copy_range_within_office_math(run):
                    return
                self.copy_range(run, self.__ref_node)
                return
            paragraph = Paragraph(self.__document)
            paragraph.append_child(run)
            self.append(NodeRange(run, run))

        def clone_ancestor_office_math(self, node: Node, officeMath: OfficeMath) -> Node:
            dummy_ref_node = None
            top = None
            parent = node.parent_node
            while True:
                clone = parent.clone(False, self)
                if dummy_ref_node is None:
                    dummy_ref_node = clone.append_child(node.clone(False))
                if top is not None:
                    clone.append_child(top)
                top = clone
                if parent is officeMath:
                    break
                parent = parent.parent_node
            self.__ref_node.insert_previous(top)
            return dummy_ref_node

        def copy_range(self, range: NodeRange, refNode: Node) -> None:
            options = NodeCopierOptions.SkipCrossStructureAnnotations | NodeCopierOptions.CloneNode
            NodeCopier.copy(range, refNode, None, self, options)

        def copy_range_within_office_math(self, range: NodeRange) -> bool:
            office_math = self.get_top_level_office_math_ancestor(range)
            if office_math is None:
                return False
            start_parent = range.start.node.parent_node
            end_parent = range.end.node.parent_node
            if not nodeutil.is_ancestor_or_self(end_parent, start_parent):
                return False
            dummy_ref_node = self.clone_ancestor_office_math(range.start.node, office_math)
            self.copy_range(range, dummy_ref_node)
            dummy_ref_node.remove()
            return True

        def finalize_building(self) -> None:
            for node in NodeFinder.find_nodes(NodeRange(self.__root, self.__root), NodeType.OfficeMath):
                current = node
                previous = current.previous_sibling
                if not isinstance(previous, OfficeMath):
                    continue
                current_source = self.__result_to_source_dictionary[current]
                previous_source = self.__result_to_source_dictionary[previous]
                if current_source is not previous_source and not current.is_top_level:
                    continue
                if self.move_child_nodes(current, previous):
                    current.remove()

        def get_result_by_source(self, source: Node) -> Node:
            return dictionaryextension.get_value_or_null(self.__source_to_result_dictionary, source)

        def get_result_range(self) -> NodeRange:
            self.finalize_building()
            return fieldutil.build_field_result_node_range(self.__root, self.__root)

        @overload
        @staticmethod
        def get_top_level_office_math_ancestor(range: NodeRange, /) -> OfficeMath: ...
        @overload
        @staticmethod
        def get_top_level_office_math_ancestor(node: Node, /) -> OfficeMath: ...
        @staticmethod
        def get_top_level_office_math_ancestor(range: NodeRange | Node, /) -> OfficeMath:
            if isinstance(range, NodeRange):
                start_ancestor = FieldQuoteUpdater.ResultBuilder.get_top_level_office_math_ancestor(range.start.node)
                end_ancestor = FieldQuoteUpdater.ResultBuilder.get_top_level_office_math_ancestor(range.end.node)
                return start_ancestor if start_ancestor is end_ancestor else None
            office_math = range.get_ancestor(NodeType.OfficeMath)
            if office_math is None:
                return None
            return office_math.get_top_level_office_math()

        @property
        def is_empty(self) -> bool:
            return self.__is_empty

        @is_empty.setter
        def is_empty(self, value: bool) -> None:
            self.__is_empty = value

        @staticmethod
        def move_child_nodes(source: CompositeNode, target: CompositeNode) -> bool:
            children = source.get_child_nodes(NodeType.Any, False).to_array()
            for child in children:
                if not target.can_insert(child):
                    return False
                target.append_child(child)
            return True

        def notify_node_cloned(self, source: Node, clone: Node) -> None:
            self.__source_to_result_dictionary[source] = clone
            self.__result_to_source_dictionary[clone] = source

    class ShadowDocument(CompositeNode):
        def __init__(self, document: DocumentBase) -> None:
            super().__init__()
            self.set_document(document)

        def accept(self, visitor: DocumentVisitor) -> bool:
            return True

        def accept_end(self, visitor: DocumentVisitor) -> VisitorAction:
            return VisitorAction.Continue

        def accept_start(self, visitor: DocumentVisitor) -> VisitorAction:
            return VisitorAction.Continue

        @property
        def node_type(self) -> NodeType:
            return NodeType.Document

    def __init__(self, field: Field) -> None:
        self.__field: Field = field
        self.__result: NodeRange = None
        self.__builder: FieldQuoteUpdater.ResultBuilder = None
        self.__error_text: str = None

    def append_table_content(self, builder: FieldQuoteUpdater.ResultBuilder, table: Table) -> None:
        paragraph = Paragraph(self.__field.document)
        for row in table.rows:
            for cell in row.cells:
                for node in NodeRange(cell, cell):
                    if isinstance(node, IInline):
                        paragraph.append_child(node.clone(False))

        if not paragraph.has_child_nodes:
            return

        builder.append(NodeRange(paragraph.first_child, paragraph.last_child))

    @staticmethod
    def find_table(range: NodeRange) -> Table:
        for node in range:
            if node.node_type == NodeType.Table:
                return node
        return None