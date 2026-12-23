from __future__ import annotations

import re
from typing import Any, overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.markdown.ilinkedlistnode import ILinkedListNode
    from aspose.words_foss.rw.markdown.linkedliststate import LinkedListState
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    LinkedListState = _lazy_import(globals(), 'LinkedListState', 'aspose.words_foss.rw.markdown.linkedliststate', 'LinkedListState')


class LinkedList:
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, parentList: LinkedList, /) -> None: ...

    def __init__(self, parentList: LinkedList = ..., /) -> None:
        if parentList is ...:
            self.__state: LinkedListState = LinkedListState()
            self.__current_node: ILinkedListNode = None
            self.__prev_item: ILinkedListNode = None
        else:
            self.__state = parentList.__state
            self.__current_node = parentList.__current_node
            self.__prev_item = parentList.__prev_item

    def append(self, node: ILinkedListNode) -> bool:
        if not node.is_not_included:
            raise InvalidOperationException("An object already included into list.")

        if self.__current_node is None:
            self.insert_first_item(node)
        else:
            next_node = self.__current_node.next_node
            self.__current_node.next_node = node
            node.prev_node = self.__current_node
            node.next_node = next_node

            if next_node is None:
                self.__state.tail = node
                node.index = self.__state.get_next_index()
            else:
                next_node.prev_node = node

                # If there is a skipped index (if a node was removed).
                if next_node.index > self.__current_node.index + 1:
                    node.index = self.__current_node.index + 1
                else:
                    node.index = self.__current_node.index
                    self.calculate_secondary_index(node)
        return True

    @staticmethod
    def calculate_secondary_index(node: ILinkedListNode) -> None:
        # WORDSNET-24888 API performance issue with large documents.
        # Performance optimization: Use dispersed secondary indexes to minimize following nodes
        # secondary index updating time.
        BIG_INCREMENT = 1000000000
        SMALL_INCREMENT = 100000

        if node.next_node.index != node.index:
            node.secondary_index = node.prev_node.secondary_index + BIG_INCREMENT
        else:
            secondary_index = node.prev_node.secondary_index + 1
            if secondary_index < node.next_node.secondary_index:
                node.secondary_index = secondary_index
            else:
                secondary_index = node.prev_node.secondary_index + SMALL_INCREMENT
                node.secondary_index = secondary_index
                next_node = node.next_node
                while (
                    (next_node is not None)
                    and (next_node.index == node.index)
                    and (next_node.secondary_index <= secondary_index)
                ):
                    secondary_index += SMALL_INCREMENT
                    next_node.secondary_index = secondary_index
                    next_node = next_node.next_node

    def clone(self) -> LinkedList:
        clone = LinkedList(self)
        return clone

    @property
    def current(self) -> ILinkedListNode:
        if self.__current_node is None:
            return None

        if self.__current_node.is_not_included:
            while self.__current_node is not None and self.__current_node.is_not_included:
                self.__current_node = self.__current_node.next_node

            self.__prev_item = None if self.__current_node is None else self.__current_node.prev_node

        return self.__current_node

    @property
    def get_head_test(self) -> ILinkedListNode:
        return self.__state.head

    def get_node_test(self, p: str) -> ILinkedListNode:
        node = self.__state.head

        while node is not None:
            if str(node) == p:
                return node
            node = node.next_node

        return node

    @property
    def get_tail_test(self) -> ILinkedListNode:
        return self.__state.tail

    def insert(self, node: ILinkedListNode) -> None:
        if not node.is_not_included:
            raise InvalidOperationException("An object already included into list.")

        if self.is_empty:
            self.insert_first_item(node)
        else:
            if self.__current_node is None:
                raise InvalidOperationException("There is no current object.")

            node.prev_node = self.__current_node.prev_node
            self.__current_node.prev_node = node
            node.next_node = self.__current_node

            if node.prev_node is None:
                node.index = node.next_node.index - 1
                self.__state.head = node
            else:
                node.prev_node.next_node = node

                # If there is a skipped index (if a node was removed).
                if node.next_node.index > node.prev_node.index + 1:
                    node.index = node.prev_node.index + 1
                else:
                    node.index = node.prev_node.index
                    self.calculate_secondary_index(node)

            self.__prev_item = self.__current_node.prev_node

    def insert_first_item(self, node: ILinkedListNode) -> None:
        node.index = self.__state.get_next_index()
        self.__state.head = node
        self.__state.tail = node
        self.__prev_item = node

    @property
    def is_after(self) -> bool:
        return self.__current_node is None and self.__prev_item is not None

    @property
    def is_empty(self) -> bool:
        return self.__state.head is None

    @property
    def is_first(self) -> bool:
        if self.__current_node is None:
            raise InvalidOperationException("There is no current object.")

        return self.__current_node is self.__state.head

    @property
    def is_last(self) -> bool:
        if self.__current_node is None:
            raise InvalidOperationException("There is no current object.")

        return self.__current_node is self.__state.tail

    @property
    def is_more_than_one_node(self) -> bool:
        return (not self.is_empty) and self.__state.head.next_node is not None

    @staticmethod
    def is_this_order(left: ILinkedListNode, right: ILinkedListNode) -> bool:

        # TODO Normally we shall make sure that left and right are from the same list, which is this one.

        if left is right:
            return False

        if left.index != right.index:
            return left.index < right.index

        if left.secondary_index != right.secondary_index:
            return left.secondary_index < right.secondary_index

        # This happens if both indexes match. Internal error.
        raise InvalidOperationException("Linked list is in invalid state.")

    @property
    def is_void(self) -> bool:
        return self.__current_node is None

    def move_first(self) -> bool:
        if self.is_empty:
            return False

        self.__current_node = self.__state.head
        self.__prev_item = None

        return True

    def move_last(self) -> bool:
        if self.is_empty:
            return False

        self.__current_node = self.__state.tail
        self.__prev_item = self.__current_node.prev_node

        return True

    def move_next(self) -> bool:
        if self.is_empty:
            return False

        if self.__current_node is None:
            if self.__prev_item is None:
                return self.move_first()

            return False

        self.__prev_item = self.__current_node
        self.__current_node = self.__current_node.next_node

        # Skip removed/not-added nodes if any.
        while (self.__current_node is not None) and self.__current_node.is_not_included:
            self.__current_node = self.__current_node.next_node

        if self.__current_node is not None:
            self.__prev_item = self.__current_node.prev_node

        return self.__current_node is not None

    def move_object(self, obj: ILinkedListNode) -> None:
        if not self.move_object_safe(obj):
            raise InvalidOperationException("Object is not in the list.")

    def move_object_safe(self, obj: ILinkedListNode) -> bool:
        if obj.is_not_included:
            return False
        self.__current_node = obj
        self.__prev_item = self.__current_node.prev_node
        return True

    def move_previous(self) -> bool:
        if self.is_empty:
            return False

        if self.__current_node is not None and self.__current_node.prev_node is not self.__prev_item:
            self.__prev_item = self.__current_node.prev_node

        if self.__prev_item is None:
            if self.__current_node is None:
                return False

            self.reset()

            return False

        self.__current_node = self.__prev_item
        self.__prev_item = self.__prev_item.prev_node

        return True

    @property
    def next(self) -> ILinkedListNode:
        return None if self.__current_node is None else self.__current_node.next_node

    @property
    def previous(self) -> ILinkedListNode:
        return None if self.__current_node is None else self.__current_node.prev_node

    def remove_current_node(self) -> None:
        if self.__current_node is None:
            return

        prev_ = self.__current_node.prev_node
        next_ = self.__current_node.next_node

        if prev_ is None:
            self.__state.head = next_
        else:
            prev_.next_node = next_

        if next_ is None:
            self.__state.tail = prev_
        else:
            next_.prev_node = prev_

        self.__current_node.mark_as_removed()

        self.__current_node = next_
        self.__prev_item = prev_

    def reset(self) -> None:
        self.__prev_item = None
        self.__current_node = None

    def dd(self, first: int | None = 0, length: int = 100) -> None:
        if self.is_empty:
            pass
        else:
            bbt = self.clone()
            if self.is_void and not self.is_after:
                pass
            if first is not None:
                bbt.reset()
                for _ in range(first):
                    bbt.move_next()
            else:
                # Need bbt before the first node to dump.
                # When first == null w want to dump from current node
                bbt.move_previous()

            while bbt.move_next():
                length -= 1
                if length < 0:
                    break

                # NOTE This has side effect on 'this' as it could change mCurrentNode if it's currently over deleted object.
                if self.current is bbt.current:
                    pass

                label = "" if first is None else str(first)
                if first is not None:
                    first += 1
                node = bbt.current

            if self.is_after:
                pass

    def ddif(self, first: int = 0, length: int = 100) -> None:
        with LinkedList.FieldIndentTraceListener("Default"):
            self.dd(first, length)

    def __iter__(self) -> LinkedList:
        return self

    def __next__(self) -> ILinkedListNode:
        if self.move_next():
            return self.current
        raise StopIteration

    class FieldIndentTraceListener:
        __field_regex: re.Pattern[str] = re.compile(
            r"None-Field(Point|Start|End)(\d+)\[([^\]]+)\]",
            re.IGNORECASE | re.DOTALL,
        )

        def __init__(self, nestedName: str) -> None:
            # Trace listeners are not ported: there is no listener to nest, so the field is None.
            self.__nested: Any = None
            self.__level: int = 0
            self.__delta: int = 0

        def __enter__(self) -> LinkedList.FieldIndentTraceListener:
            return self

        def __exit__(self, exc_type, exc_value, traceback) -> None:
            self.dispose(True)

        def dispose(self, disposing: bool) -> None:
            # Trace listener registration is not ported.
            self.__nested = None

        def update_indent(self, message: str) -> str:
            self.__level += self.__delta
            self.__delta = 0

            m = self.__field_regex.search(message)
            if m is not None:
                kind = m.group(1).lower()
                if kind == "start":
                    self.__delta = 1
                elif kind == "end":
                    self.__level -= 1
                elif kind == "point":
                    self.__level -= 1
                    self.__delta = 1
                else:
                    pass

            message = message.replace("\t", "    ")
            if self.__level > 0:
                message = " " * self.__level + message
            return message

        def write(self, message: str) -> None:
            message = self.update_indent(message)
            if self.__nested is not None:
                self.__nested.write(message)

        def write_line(self, message: str) -> None:
            message = self.update_indent(message)
            if self.__nested is not None:
                self.__nested.write_line(message)