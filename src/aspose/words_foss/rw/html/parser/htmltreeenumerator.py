from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.parser.htmlnode import HtmlNode

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode


class HtmlTreeEnumerator:
    def __init__(self, root: 'HtmlElementNode') -> None:

        self.__root: HtmlNode = root
        self.__current: HtmlNode = None
        self.__is_start: bool = True
        self.__skip_current_sub_tree: bool = False

    @property
    def current(self) -> HtmlNode:
        return self.__current

    def dont_enumerate_current_sub_tree(self) -> None:
        self.__skip_current_sub_tree = True

    @property
    def is_start(self) -> bool:
        return self.__is_start

    def move_next(self) -> bool:
        from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode

        # No current node. Either the enumeration hasn't been started yet or it has already been completed.
        if self.__current is None:
            if self.__is_start:
                # Not started. Start the enumeration.
                self.__current = self.__root
                self.__is_start = True
                # Reset the flag if it was set before the enumeration started.
                self.__skip_current_sub_tree = False
                return True
            else:
                # Completed.
                return False

        # If we're moving forward (deeper) and there can be children to visit.
        if self.__is_start and not self.__skip_current_sub_tree and isinstance(self.__current, HtmlElementNode):
            children = self.__current.children
            if children.count > 0:
                # There are children. Let's move forward and visit the first child.
                self.__current = children[0]
            else:
                # The current element has no children. We start moving backwards and re-visit the element
                # for the second time.
                self.__is_start = False
        # We have completed (or skipped) enumeration of a sub-tree and are moving right and backward.
        elif self.__current is self.__root:
            # The last move that completes the enumeration. We have visited the whole sub-tree and returned to
            # the root node.
            self.__current = None
        # Not the last move. There are more nodes to visit in the sub-tree.
        elif self.__current.next_sibling is not None:
            # Visit the next sibling if there is one.
            self.__current = self.__current.next_sibling
            self.__is_start = True
        else:
            # If there are no more siblings, re-visit the parent element for the second time. We have enumerated all of
            # its children.
            self.__current = self.__current.parent
            self.__is_start = False

        # The current node has changed, which means we have a new sub-tree to visit. We always visit sub-trees unless
        # we're explicitly told not to.
        self.__skip_current_sub_tree = False

        return self.__current is not None

    def __iter__(self) -> 'HtmlTreeEnumerator':
        return self

    def __next__(self) -> HtmlNode:
        if not self.move_next():
            raise StopIteration
        return self.current