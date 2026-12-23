from __future__ import annotations

import copy
from abc import ABC, abstractmethod
from typing import overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.nodes.navigation.documentpositionmovement import DocumentPositionMovement
    from dotnet.exceptions import ArgumentNullException
    from aspose.words_foss.model.nodes.navigation.idocumentpositionlistener import IDocumentPositionListener
    from aspose.words_foss.model.nodes.node import Node
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    CompositeNode = _lazy_import(globals(), 'CompositeNode', 'aspose.words_foss.model.nodes.compositenode', 'CompositeNode')
    DocumentPositionMovement = _lazy_import(globals(), 'DocumentPositionMovement', 'aspose.words_foss.model.nodes.navigation.documentpositionmovement', 'DocumentPositionMovement')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')


class DocumentPosition:
    Void: DocumentPosition
    __not_initialized: int = -1

    @classmethod
    def _static_init(cls) -> None:
        cls.Void = cls(None)

    @overload
    def __init__(self, node: Node, /) -> None: ...
    @overload
    def __init__(self, node: Node, offset: int, /) -> None: ...
    @overload
    def __init__(self, node: Node, offset: int, accessor: DocumentPosition.IDocumentTreeAccessor, /) -> None: ...
    def __init__(self, node: Node, offset: int = ..., accessor: DocumentPosition.IDocumentTreeAccessor = ..., /) -> None:
        if offset is ...:
            offset = 0
        if accessor is ...:
            accessor = DocumentPosition.DefaultAccessor()
        self.__node = node
        self.__accessor = accessor
        self.offset = offset
        self.reset_length()

    def clone(self) -> DocumentPosition:
        return copy.copy(self)

    @staticmethod
    def create_position_after(node: Node) -> DocumentPosition:
        position = DocumentPosition(node)
        position.move_node_end()
        return position

    @staticmethod
    def create_position_before(node: Node) -> DocumentPosition:
        position = DocumentPosition(node)
        position.move_node_start()
        return position

    @property
    def is_end(self) -> bool:
        return self.length <= self.offset

    @property
    def is_end_of_non_composite(self) -> bool:
        return not self.node.is_composite and self.is_end

    def is_equal(self, position: DocumentPosition) -> bool:
        if position is None:
            return False
        return self.is_same_node(position) and self.offset == position.offset

    def is_same_node(self, position: DocumentPosition) -> bool:
        if position is None:
            return False
        return self.node is position.node

    @property
    def is_start(self) -> bool:
        return 0 >= self.offset

    @property
    def is_void(self) -> bool:
        return self.node is None

    @property
    def length(self) -> int:
        # This will always calculate zero length for Zlns since in structs cannot initialize mLength to -1.
        if self.__length == self.__not_initialized:
            # WORDSNET-15827 Set non-zero length for run with "Ruby" to avoid wrong positioning in the document.
            if NodeType.Run == self.node.node_type and not self.node.run_pr.contains(fontattr.Ruby):
                self.__length = self.node.get_text_length()
            else:
                self.__length = 1
        return self.__length

    @overload
    def move(self, root: Node, isForward: bool, isDeep: bool, isGlobal: bool, isInside: bool, isAround: bool, /) -> bool: ...
    @overload
    def move(self, root: Node, isForward: bool, isDeep: bool, isGlobal: bool, isInside: bool, isAround: bool, listener: IDocumentPositionListener, /) -> bool: ...
    def move(self, root: Node, isForward: bool, isDeep: bool, isGlobal: bool, isInside: bool, isAround: bool, listener: IDocumentPositionListener = ..., /) -> bool:
        if listener is ...:
            listener = None

        # First move.
        if self.is_void:
            # If node is not specified and we have no root then we cannot move.
            if root is None:
                raise ArgumentNullException("root")
            self.node = root
            self.offset = 0 if isForward else self.length
            return True

        # Normalize offset.
        self.offset = min(self.length, max(0, self.offset))

        movement = DocumentPositionMovement.None_

        if self.move_inside(isForward, isInside, isAround):
            movement = DocumentPositionMovement.Inside
        elif self.move_below(root, isForward, isDeep, isGlobal):
            movement = DocumentPositionMovement.Below
        elif self.move_start_end(isForward, isAround):
            movement = DocumentPositionMovement.StartEnd
        elif self.move_sibling(root, isForward):
            movement = DocumentPositionMovement.Sibling
        elif self.move_above(root, isForward, isDeep, isGlobal, isInside, isAround):
            movement = DocumentPositionMovement.Above

        if movement != DocumentPositionMovement.None_:
            if listener is not None:
                listener.notify_moved(movement)
            return True
        else:
            return False

    def move_above(self, root: Node, isForward: bool, isDeep: bool, isGlobal: bool, isInside: bool, isAround: bool) -> bool:
        if self.node is root:
            return False

        parent = self.__accessor.parent_node(self.node)

        if parent is None:
            return False

        if not isGlobal and root is not parent and nodeutil.is_story_node_type(parent):
            return False

        self.node = parent
        self.offset = self.length if isForward else 0

        return isAround or self.move(root, isForward, isDeep, isGlobal, isInside, False)

    def move_below(self, root: Node, isForward: bool, isDeep: bool, isGlobal: bool) -> bool:
        if not isDeep:
            return False

        if not ((isForward and self.is_start) or (not isForward and self.is_end)):
            return False

        # Don't descend into other story, except if it is root node.
        if not isGlobal and self.node is not root and nodeutil.is_story_node_type(self.node):
            return False

        if not self.node.is_composite:
            return False

        old_node: CompositeNode = self.node

        if self.__accessor.first_child(old_node) is None:
            return False

        self.node = self.__accessor.first_child(old_node) if isForward else self.__accessor.last_child(old_node)
        self.offset = 0 if isForward else self.length

        return True

    def move_inside(self, isForward: bool, isInside: bool, isAround: bool) -> bool:
        if isinstance(self.node, CompositeNode):
            return False

        if not isInside:
            return False

        if isForward:
            if self.offset + (1 if isAround else 2) > self.length:
                return False

            self.offset += 1
        else:
            if self.offset - (1 if isAround else 2) < 0:
                return False

            self.offset -= 1

        return True

    def move_next(self, isByNode: bool) -> bool:
        result = self.move(None, True, True, True, not isByNode, True)

        if result and not self.is_end_of_non_composite:
            # Move over a non-composite end.
            result = self.move(None, True, True, True, not isByNode, True)

        return result

    def move_node_end(self) -> None:
        self.offset = self.length

    def move_node_start(self) -> None:
        self.offset = 0

    def move_sibling(self, root: Node, isForward: bool) -> bool:
        if root is self.node:
            return False

        if isForward and self.__accessor.next_sibling(self.node) is not None:
            self.node = self.__accessor.next_sibling(self.node)
            self.offset = 0
            return True

        if not isForward and self.__accessor.previous_sibling(self.node) is not None:
            self.node = self.__accessor.previous_sibling(self.node)
            self.offset = self.length
            return True

        return False

    def move_start_end(self, isForward: bool, isAround: bool) -> bool:
        if not isAround:
            return False

        if isForward:
            if self.is_end:
                return False

            self.move_node_end()
        else:
            if self.is_start:
                return False

            self.move_node_start()

        return True

    @property
    def node(self) -> Node:
        return self.__node

    @node.setter
    def node(self, value: Node) -> None:
        self.__node = value

        # Reset cached length of the node.
        self.reset_length()

    @property
    def offset(self) -> int:
        return self.__offset

    @offset.setter
    def offset(self, value: int) -> None:
        self.__offset = value

    def reset_length(self) -> None:
        self.__length = self.__not_initialized

    def to_string(self) -> str:
        return "Void" if self.is_void else str(self.offset) + " " + self.node.to_string()

    def __str__(self) -> str:
        return self.to_string()

    class IDocumentTreeAccessor(ABC):
        @abstractmethod
        def first_child(self, node: Node) -> Node:
            raise NotImplementedError

        @abstractmethod
        def last_child(self, node: Node) -> Node:
            raise NotImplementedError

        @abstractmethod
        def next_sibling(self, node: Node) -> Node:
            raise NotImplementedError

        @abstractmethod
        def parent_node(self, node: Node) -> CompositeNode:
            raise NotImplementedError

        @abstractmethod
        def previous_sibling(self, node: Node) -> Node:
            raise NotImplementedError

    class DefaultAccessor(IDocumentTreeAccessor):
        def first_child(self, node: Node) -> Node:
            return node.first_child if isinstance(node, CompositeNode) else None

        def last_child(self, node: Node) -> Node:
            return node.last_child if isinstance(node, CompositeNode) else None

        def next_sibling(self, node: Node) -> Node:
            return node.next_sibling

        def parent_node(self, node: Node) -> CompositeNode:
            return node.parent_node

        def previous_sibling(self, node: Node) -> Node:
            return node.previous_sibling


DocumentPosition._static_init()