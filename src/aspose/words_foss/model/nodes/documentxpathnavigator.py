from __future__ import annotations

import re
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.xml import NameTable
    from dotnet.xml import XmlNameTable
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodelist import NodeList
else:
    NameTable = _lazy_import(globals(), 'NameTable', 'dotnet.xml', 'NameTable')
    NodeList = _lazy_import(globals(), 'NodeList', 'aspose.words_foss.model.nodes.nodelist', 'NodeList')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase


class DocumentXPathNavigator:
    @overload
    def __init__(self, node: Node, /) -> None: ...
    @overload
    def __init__(self, src: DocumentXPathNavigator, /) -> None: ...
    def __init__(self, node: Node | DocumentXPathNavigator, /) -> None:
        if isinstance(node, DocumentXPathNavigator):
            src = node
            self.__doc: DocumentBase = src.__doc
            self.__current_node: Node = src.__current_node
            # Clones can share the same name table okay.
            self.__name_table: NameTable = src.__name_table
        else:
            self.__doc: DocumentBase = node.document
            self.__current_node: Node = node
            self.__name_table: NameTable = NameTable()
            self.__name_table.add("")

    @property
    def base_uri(self) -> str:
        return ""

    def clone(self) -> object:
        return DocumentXPathNavigator(self)

    @property
    def current_node(self) -> Node:
        return self.__current_node

    def get_attribute(self, localName: str, namespaceURI: str) -> str:
        return ""

    def get_namespace(self, name: str) -> str:
        return ""

    @property
    def has_attributes(self) -> bool:
        return False

    @property
    def has_children(self) -> bool:
        node = self.__current_node
        return node.is_composite and node.first_child is not None

    @property
    def is_empty_element(self) -> bool:
        return False

    def is_same_position(self, other: object) -> bool:
        return self.__current_node is other.__current_node

    @property
    def local_name(self) -> str:
        name = self.name
        self.__name_table.add(name)
        return self.__name_table.get(name)

    @overload
    def move_to(self, other: object, /) -> bool: ...
    @overload
    def move_to(self, node: Node, /) -> bool: ...
    def move_to(self, other: object | Node, /) -> bool:
        node = other.__current_node if isinstance(other, DocumentXPathNavigator) else other
        if node is not None:
            self.__current_node = node
            return True
        else:
            return False

    def move_to_attribute(self, localName: str, namespaceURI: str) -> bool:
        return False

    def move_to_first(self) -> bool:
        parent = self.__current_node.parent_node
        if parent is None:
            return False
        return self.move_to(parent.first_child)

    def move_to_first_attribute(self) -> bool:
        return False

    def move_to_first_child(self) -> bool:
        node = self.__current_node
        return node.is_composite and self.move_to(node.first_child)

    def move_to_first_namespace(self, namespaceScope: int) -> bool:
        return False

    def move_to_id(self, id: str) -> bool:
        return False

    def move_to_namespace(self, name: str) -> bool:
        return False

    def move_to_next(self) -> bool:
        return self.move_to(self.__current_node.next_sibling)

    def move_to_next_attribute(self) -> bool:
        return False

    def move_to_next_namespace(self, namespaceScope: int) -> bool:
        return False

    def move_to_parent(self) -> bool:
        return self.move_to(self.__current_node.parent_node)

    def move_to_previous(self) -> bool:
        return self.move_to(self.__current_node.previous_sibling)

    def move_to_root(self) -> None:
        self.move_to(self.__doc)

    @property
    def name(self) -> str:
        return type(self.__current_node).__name__

    @property
    def name_table(self) -> XmlNameTable:
        return self.__name_table

    @property
    def namespace_uri(self) -> str:
        return self.__name_table.get("")

    @property
    def node_type(self) -> int:
        if self.__current_node.node_type in (NodeType.Document, NodeType.GlossaryDocument):
            return 0  # XPathNodeType.Root
        return 1  # XPathNodeType.Element

    @property
    def prefix(self) -> str:
        return self.__name_table.get("")

    @staticmethod
    def select_nodes(node: Node, xpath: str) -> NodeList:
        return NodeList(_NavigatorIterator([DocumentXPathNavigator(n) for n in _select(node, xpath)]))

    @staticmethod
    def select_single_node(node: Node, xpath: str) -> Node:
        nodes = _select(node, xpath)
        return nodes[0] if nodes else None

    @property
    def value(self) -> str:
        return self.__current_node.get_text()

    @property
    def xml_lang(self) -> str:
        return ""

class _NavigatorIterator:
    def __init__(self, navigators: list) -> None:
        self.__navigators = navigators
        self.__index = -1

    @property
    def current(self) -> DocumentXPathNavigator:
        return self.__navigators[self.__index]

    def move_next(self) -> bool:
        self.__index += 1
        return self.__index < len(self.__navigators)


_STEP = re.compile(r"(?:([a-z-]+)::)?(\.\.|\.|\*|[A-Za-z_][\w.]*)((?:\[[^\]]*\])*)$")
_PREDICATE = re.compile(r"\[([^\]]*)\]")


def _children(node: Node) -> list:
    out = []
    if node.is_composite:
        child = node.first_child
        while child is not None:
            out.append(child)
            child = child.next_sibling
    return out


def _descendants_or_self(node: Node) -> list:
    out = [node]
    for child in _children(node):
        out.extend(_descendants_or_self(child))
    return out


def _axis(node: Node, axis: str, xpath: str) -> list:
    if axis == "child":
        return _children(node)
    if axis == "self":
        return [node]
    if axis == "parent":
        return [node.parent_node] if node.parent_node is not None else []
    if axis == "descendant":
        return _descendants_or_self(node)[1:]
    if axis == "descendant-or-self":
        return _descendants_or_self(node)
    if axis in ("following-sibling", "preceding-sibling"):
        if node.parent_node is None:
            return []
        siblings = _children(node.parent_node)
        index = next(i for i, sibling in enumerate(siblings) if sibling is node)
        return siblings[index + 1:] if axis == "following-sibling" else siblings[:index][::-1]
    raise _unsupported(xpath)


def _unsupported(xpath: str) -> NotImplementedError:
    return NotImplementedError(f"XPath expression not supported by the port: {xpath}")


def _select(node: Node, xpath: str) -> list:
    path = xpath.strip()
    root = node
    while root.parent_node is not None:
        root = root.parent_node
    contexts = [node]
    if path.startswith("//"):
        contexts, path = _descendants_or_self(root), path[2:]
    elif path.startswith("/"):
        contexts, path = [root], path[1:]
    if not path:
        return contexts
    parts = re.split(r"(//|/)", path)
    steps = [(parts[0], False)] + [(parts[i + 1], parts[i] == "//") for i in range(1, len(parts) - 1, 2)]
    for text, deep in steps:
        if deep:
            seen = {}
            for ctx in contexts:
                for n in _descendants_or_self(ctx):
                    seen.setdefault(id(n), n)
            contexts = list(seen.values())
        match = _STEP.match(text.strip())
        if match is None:
            raise _unsupported(xpath)
        axis, name, predicates = match.group(1) or "child", match.group(2), _PREDICATE.findall(match.group(3))
        selected, seen = [], set()
        for ctx in contexts:
            if name == ".":
                candidates = [ctx]
            elif name == "..":
                candidates = [ctx.parent_node] if ctx.parent_node is not None else []
            else:
                candidates = [c for c in _axis(ctx, axis, xpath) if name == "*" or type(c).__name__ == name]
            for predicate in predicates:
                predicate = predicate.strip()
                if predicate == "last()":
                    candidates = candidates[-1:]
                elif predicate.isdigit():
                    index = int(predicate)
                    candidates = candidates[index - 1:index] if index >= 1 else []
                else:
                    raise _unsupported(xpath)
            for c in candidates:
                if id(c) not in seen:
                    seen.add(id(c))
                    selected.append(c)
        contexts = selected
    order = {id(n): i for i, n in enumerate(_descendants_or_self(root))}
    return sorted(contexts, key=lambda n: order.get(id(n), 0))
