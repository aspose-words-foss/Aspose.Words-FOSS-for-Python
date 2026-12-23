from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.nodes.nodematchers.nodematcher import NodeMatcher
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes import nodeutil
else:
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.node import Node


class NodeTypeMatcher(NodeMatcher):
    __any_matcher: NodeTypeMatcher
    __special_char_matcher: NodeTypeMatcher
    __run_matcher: NodeTypeMatcher

    @overload
    def __init__(self, type: NodeType, /) -> None: ...
    @overload
    def __init__(self, types: list[NodeType], /) -> None: ...
    def __init__(self, type: NodeType | list[NodeType], /) -> None:
        self.__type: NodeType = NodeType.Any
        self.__types: list[NodeType] | None = None
        self.__is_skip_markup_nodes: bool = False
        if isinstance(type, list):
            self.__types = type
        else:
            self.__type = type
        self.setup_is_skip_markup_nodes()

    @staticmethod
    def get_matcher(type: NodeType) -> NodeTypeMatcher:
        if type == NodeType.Any:
            return NodeTypeMatcher.__any_matcher
        if type == NodeType.SpecialChar:
            return NodeTypeMatcher.__special_char_matcher
        if type == NodeType.Run:
            return NodeTypeMatcher.__run_matcher
        return NodeTypeMatcher(type)

    def is_match(self, node: Node) -> bool:
        if self.__types is not None:
            for node_type in self.__types:
                if node.node_type == node_type:
                    return True
            return False
        return (self.__type == NodeType.Any) or (node.node_type == self.__type)

    @property
    def is_skip_markup_nodes(self) -> bool:
        return self.__is_skip_markup_nodes

    def setup_is_skip_markup_nodes(self) -> None:
        if self.__types is not None and len(self.__types) > 0:
            for node_type in self.__types:
                # Check if at least one non-skipped type exists.
                if not nodeutil.is_skip_markup_nodes_in_flat_enumeration(node_type):
                    self.__is_skip_markup_nodes = False
                    return
            self.__is_skip_markup_nodes = True
            return
        self.__is_skip_markup_nodes = nodeutil.is_skip_markup_nodes_in_flat_enumeration(self.__type)

    @classmethod
    def _static_init(cls) -> None:
        cls.__any_matcher = cls(NodeType.Any)
        cls.__special_char_matcher = cls(NodeType.SpecialChar)
        cls.__run_matcher = cls(NodeType.Run)


NodeTypeMatcher._static_init()