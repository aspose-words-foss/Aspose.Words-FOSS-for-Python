from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
    from aspose.words_foss.rw.html.parser.htmltreeenumerator import HtmlTreeEnumerator
    from aspose.words_foss.rw.html.parser.xmlserializationcontext import XmlSerializationContext


class HtmlNode(ABC):
    def __init__(self) -> None:
        self.__parent: "HtmlElementNode" = None
        self.__previous_sibling: "HtmlNode" = None
        self.__next_sibling: "HtmlNode" = None

    def build_box_layout(self) -> None:
        from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
        from aspose.words_foss.rw.html.parser.htmltreeenumerator import HtmlTreeEnumerator

        if not isinstance(self, HtmlElementNode):
            return
        root = self

        # Subtrees with preformatted whitespace require special processing. We remember the root of such a subtree while
        # traversing its children.
        preformatted_whitespace_subtree_root: HtmlNode | None = None

        enumerator = HtmlTreeEnumerator(root)
        while enumerator.move_next():
            if (
                enumerator.is_start
                and preformatted_whitespace_subtree_root is None
                and enumerator.current.is_preformatted_whitespace_node()
            ):
                # We're entering a preformatted whitespace subtree.
                preformatted_whitespace_subtree_root = enumerator.current

            preformatted_whitespace = preformatted_whitespace_subtree_root is not None
            process_subtree = enumerator.current.build_node_box_layout(
                enumerator.is_start, preformatted_whitespace
            )
            if not process_subtree:
                # Note that after this call the current element won't be visited again while normally each element is
                # visited twice.
                enumerator.dont_enumerate_current_sub_tree()

            if (not enumerator.is_start or not process_subtree) and (
                enumerator.current is preformatted_whitespace_subtree_root
            ):
                # We're leaving a preformatted whitespace subtree.
                preformatted_whitespace_subtree_root = None

    @abstractmethod
    def build_node_box_layout(self, isStart: bool, preformattedWhitespace: bool) -> bool:
        raise NotImplementedError

    @abstractmethod
    def contains_text(self) -> bool:
        raise NotImplementedError

    @abstractmethod
    def is_box_or_contains_boxes(self) -> bool:
        raise NotImplementedError

    def is_preformatted_whitespace_node(self) -> bool:
        # Whitespace of most nodes is not preformatted by default.
        return False

    @property
    def next_sibling(self) -> HtmlNode:
        return self.__next_sibling

    @next_sibling.setter
    def next_sibling(self, value: HtmlNode) -> None:
        self.__next_sibling = value

    @property
    def parent(self) -> HtmlElementNode:
        return self.__parent

    @parent.setter
    def parent(self, value: HtmlElementNode) -> None:
        self.__parent = value

    @property
    def previous_sibling(self) -> HtmlNode:
        return self.__previous_sibling

    @previous_sibling.setter
    def previous_sibling(self, value: HtmlNode) -> None:
        self.__previous_sibling = value

    @overload
    def serialize_to_xml(self) -> str: ...
    @overload
    def serialize_to_xml(self, result: StringBuilder, serializationContext: XmlSerializationContext, /) -> None: ...
    def serialize_to_xml(
        self, result: StringBuilder = ..., serializationContext: XmlSerializationContext = ..., /
    ) -> str | None:
        if result is ...:
            from aspose.words_foss.rw.html.parser.xmlserializationcontext import XmlSerializationContext

            context = XmlSerializationContext(self)
            builder = StringBuilder()
            self.serialize_to_xml(builder, context)
            return builder.to_string()
        raise NotImplementedError