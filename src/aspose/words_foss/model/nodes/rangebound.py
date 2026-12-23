from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.revisions.displacedbytype import DisplacedByType
    from aspose.words_foss.model.nodes import nodeutil
else:
    DisplacedByType = _lazy_import(globals(), 'DisplacedByType', 'aspose.words_foss.model.revisions.displacedbytype', 'DisplacedByType')

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.nodes.node import Node


class RangeBound:
    @overload
    def __init__(self, node: Node, includeNode: bool, /) -> None: ...
    @overload
    def __init__(self, node: Node, includeNode: bool, displacingNode: Node, annotation: Node, /) -> None: ...
    def __init__(self, node: Node, includeNode: bool, displacingNode: Node = ..., annotation: Node = ..., /) -> None:
        if displacingNode is ...:
            displacingNode = None
        if annotation is ...:
            annotation = None
        self.__node = node
        self.__previous_sibling = node.previous_sibling
        self.__next_sibling = node.next_sibling
        self.__parent = node.parent_node
        self.__is_node_included = includeNode
        self.__displacing_node = displacingNode
        self.__displaced_annotation = annotation
        # Store mIsAnnotationAChildOfSdt to be able to remove the annotation during processing.
        self.__is_annotation_a_child_of_sdt = (annotation is not None) and annotation.is_ancestor_node(displacingNode)

    @property
    def displaced_annotation(self) -> Node:
        return self.__displaced_annotation

    @property
    def displaced_by_type(self) -> DisplacedByType:
        if self.__displaced_annotation is not None:
            return self.__displaced_annotation.displaced_by_custom_xml
        return DisplacedByType.Unspecified

    @property
    def displacing_node(self) -> Node:
        return self.__displacing_node

    @property
    def is_annotation_a_child_of_sdt(self) -> bool:
        return self.__is_annotation_a_child_of_sdt

    @property
    def is_node_included(self) -> bool:
        return self.__is_node_included

    @property
    def next_sibling(self) -> Node:
        return self.__next_sibling

    @property
    def node(self) -> Node:
        return self.__node

    @property
    def parent(self) -> CompositeNode:
        return self.__parent

    @property
    def previous_sibling(self) -> Node:
        return self.__previous_sibling