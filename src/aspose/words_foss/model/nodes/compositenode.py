from __future__ import annotations
from typing import Iterator, overload

from aspose.words_foss.model.nodes.compositenode_partial_part_1 import CompositeNode_partial_part_1
from aspose.words_foss.model.nodes.inodecollection import INodeCollection
from aspose.words_foss.model.nodes.node import Node
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.model.nodes.nodecollectionenumerator import NodeCollectionEnumerator
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    IInline = _lazy_import(globals(), 'IInline', 'aspose.words_foss.model.text.iinline', 'IInline')
    NodeCollectionEnumerator = _lazy_import(globals(), 'NodeCollectionEnumerator', 'aspose.words_foss.model.nodes.nodecollectionenumerator', 'NodeCollectionEnumerator')


class CompositeNode(CompositeNode_partial_part_1, Node, INodeCollection):

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, doc: 'DocumentBase', /) -> None: ...
    def __init__(self, doc: 'DocumentBase' = ..., /) -> None:
        # C# zero-initialises the fields before the base constructor runs.
        self.__first_child: Node = None
        self.__last_child: Node = None
        self.__current: Node = None
        if doc is ...:
            Node.__init__(self)
        else:
            Node.__init__(self, doc)

    def accept_children(self, visitor: DocumentVisitor) -> bool:
        # Use while "loop" instead of the usual "for" to allow the child to remove itself during visiting.
        child = self.first_child
        while child is not None:
            next_child = child.next_sibling
            if not child.accept(visitor):
                return False
            child = next_child
        return True

    @property
    def container(self) -> 'CompositeNode':
        return self

    @property
    def count(self) -> int:
        count = 0
        node = self.first_child
        while node is not None:
            count += 1
            node = node.next_sibling
        return count

    def create_navigator(self) -> object:
        from aspose.words_foss.model.nodes.documentxpathnavigator import DocumentXPathNavigator
        return DocumentXPathNavigator(self)

    @property
    def first_child(self) -> Node:
        return self.__first_child

    @property
    def first_non_annotation_child(self) -> Node:
        from aspose.words_foss.model.nodes import nodeutil
        result = self.first_child
        while result is not None and nodeutil.is_cross_structure_annotation(result):
            result = result.next_sibling
        return result

    @property
    def first_non_markup_composite_descendant(self) -> 'CompositeNode':
        from aspose.words_foss.model.nodes import nodeutil
        return nodeutil.get_first_non_markup_node_in_depth_first_traverse(self.first_child, True)

    @property
    def first_non_markup_descendant(self) -> Node:
        from aspose.words_foss.model.nodes import nodeutil
        return nodeutil.get_first_non_markup_node_in_depth_first_traverse(self.first_child, False)

    def get_children_text(self) -> str:
        builder = StringBuilder()
        self.get_children_text_internal(builder)
        return builder.to_string()

    def get_children_text_internal(self, builder: StringBuilder) -> None:
        child = self.first_child
        while child is not None:
            child.get_text_to_builder(builder)
            child = child.next_sibling

    def get_current_node(self) -> Node:
        return self.__current

    def get_end_text(self) -> str:
        return ''

    def get_enumerator(self) -> Iterator[Node]:
        return NodeCollectionEnumerator(self)

    def __iter__(self):
        return iter(self.get_enumerator())

    def get_next_matching_node(self, curNode: Node) -> Node:
        prev_node = curNode
        self.__current = self.first_child if curNode is self else curNode.next_sibling
        return prev_node

    def get_text(self) -> str:
        builder = StringBuilder()
        self.get_text_to_builder(builder)
        return builder.to_string()

    def get_text_to_builder(self, builder: StringBuilder) -> None:
        self.get_children_text_internal(builder)
        builder.append(self.get_end_text())

    @property
    def has_child_nodes(self) -> bool:
        return self.last_child is not None

    def has_inline_nodes(self) -> bool:
        child_node = self.first_child
        while child_node is not None:
            if isinstance(child_node, IInline):
                return True
            if isinstance(child_node, CompositeNode) and child_node.has_inline_nodes():
                return True
            child_node = child_node.next_sibling
        return False

    @property
    def has_non_markup_descendants(self) -> bool:
        return self.first_non_markup_descendant is not None

    @property
    def has_one_child_only(self) -> bool:
        return self.has_child_nodes and self.first_child is self.last_child

    def index_of_child_by_descendant(self, descendant: Node, skipAnnotations: bool) -> int:
        from aspose.words_foss.model.nodes import nodeutil
        index = 0
        child = self.first_child
        while child is not None:
            if not skipAnnotations or not nodeutil.is_cross_structure_annotation(child):
                if nodeutil.is_ancestor_or_self(descendant, child):
                    return index
                index += 1
            child = child.next_sibling
        return -1

    @property
    def is_composite(self) -> bool:
        return True

    @property
    def last_child(self) -> Node:
        return self.__last_child

    @property
    def last_non_annotation_child(self) -> Node:
        from aspose.words_foss.model.nodes import nodeutil
        result = self.last_child
        while result is not None and nodeutil.is_cross_structure_annotation(result):
            result = result.previous_sibling
        return result

    @property
    def last_non_markup_composite_descendant(self) -> 'CompositeNode':
        from aspose.words_foss.model.nodes import nodeutil
        return nodeutil.get_last_non_markup_node_in_depth_first_traverse(self.last_child, True)

    @property
    def last_non_markup_descendant(self) -> Node:
        from aspose.words_foss.model.nodes import nodeutil
        return nodeutil.get_last_non_markup_node_in_depth_first_traverse(self.last_child, False)

    def remove_all_children(self) -> None:
        from aspose.words_foss.model.nodes.manipulation.noderemover import NodeRemover
        NodeRemover.remove_same_parent(self.first_child, None)

    def select_nodes(self, xpath: str) -> 'NodeList':
        from aspose.words_foss.model.nodes.documentxpathnavigator import DocumentXPathNavigator
        return DocumentXPathNavigator.select_nodes(self, xpath)

    def select_single_node(self, xpath: str) -> Node:
        from aspose.words_foss.model.nodes.documentxpathnavigator import DocumentXPathNavigator
        return DocumentXPathNavigator.select_single_node(self, xpath)

    def dd(self) -> None:
        Node.dd(self)
        node = self.first_child
        while node is not None:
            node.dd()
            node = node.next_sibling


from inspect import getattr_static as _static

CompositeNode.__init__ = _api.keywords(_static(CompositeNode, '__init__'), False, [[], ['doc']])
