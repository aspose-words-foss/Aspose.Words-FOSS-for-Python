from __future__ import annotations
from typing import TYPE_CHECKING, Iterator

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.update.fieldupdatecontext import FieldUpdateContext


class FieldUpdateContextContainer:
    __parent: "FieldUpdateContextContainer" = None
    __previous_sibling: "FieldUpdateContext" = None
    __next_sibling: "FieldUpdateContext" = None
    __first_child: "FieldUpdateContext" = None
    __last_child: "FieldUpdateContext" = None

    @property
    def parent(self) -> "FieldUpdateContextContainer":
        return self.__parent

    @parent.setter
    def parent(self, value: "FieldUpdateContextContainer") -> None:
        self.__parent = value

    @property
    def previous_sibling(self) -> "FieldUpdateContext":
        return self.__previous_sibling

    @previous_sibling.setter
    def previous_sibling(self, value: "FieldUpdateContext") -> None:
        self.__previous_sibling = value

    @property
    def next_sibling(self) -> "FieldUpdateContext":
        return self.__next_sibling

    @next_sibling.setter
    def next_sibling(self, value: "FieldUpdateContext") -> None:
        self.__next_sibling = value

    @property
    def first_child(self) -> "FieldUpdateContext":
        return self.__first_child

    @first_child.setter
    def first_child(self, value: "FieldUpdateContext") -> None:
        self.__first_child = value

    @property
    def has_children(self) -> bool:
        return self.first_child is not None

    def get_sibling(self, isNext: bool) -> "FieldUpdateContext":
        return self.next_sibling if isNext else self.previous_sibling

    def set_sibling(self, isNext: bool, newSibling: "FieldUpdateContext") -> None:
        if isNext:
            self.next_sibling = newSibling
        else:
            self.previous_sibling = newSibling

    def get_edge_child(self, isLast: bool) -> "FieldUpdateContext":
        return self.__last_child if isLast else self.first_child

    def set_edge_child(self, isLast: bool, newChild: "FieldUpdateContext") -> None:
        if isLast:
            self.__last_child = newChild
        else:
            self.first_child = newChild

    def relink_sibling(self, isNext: bool, newSibling: "FieldUpdateContext") -> None:
        if self is self.parent.get_edge_child(isNext):
            self.parent.set_edge_child(isNext, newSibling)
        else:
            self.get_sibling(isNext).set_sibling(not isNext, newSibling)

    def get_enumerator(self) -> "Iterator[FieldUpdateContext]":
        return FieldUpdateContextContainer.ChildContextEnumerator(self)

    def __iter__(self):
        return iter(self.get_enumerator())

    @staticmethod
    def insert_child(parent: "FieldUpdateContextContainer", refChild: "FieldUpdateContext", newChild: "FieldUpdateContext", isAfter: bool) -> None:
        # Ensure parent container.

        # Ensure that the child context is not/was not inserted to another container.

        # Use the first or the last child if the reference child is missing.
        if refChild is None:
            refChild = parent.get_edge_child(isAfter)

        if refChild is None:
            # This is the first child.
            parent.first_child = newChild
            parent.__last_child = newChild
        else:
            # The parent container already have children.
            refChild.relink_sibling(isAfter, newChild)

            newChild.set_sibling(isAfter, refChild.get_sibling(isAfter))
            newChild.set_sibling(not isAfter, refChild)

            refChild.set_sibling(isAfter, newChild)

        newChild.parent = parent

    @staticmethod
    def remove_child(child: "FieldUpdateContext") -> None:
        # Ensure the child context is belongs to a container.
        if child.parent is None:
            return

        child.notify_update_progress_current_field_is_updated()

        # Change sibling references of the remained child contexts, but do not change sibling references of
        # the context being removed not to break any existing child context enumeration.
        child.relink_sibling(False, child.next_sibling)
        child.relink_sibling(True, child.previous_sibling)

        # Reset the parent container of the removed context, so it could not be removed multiple times
        # (see the guard at the top).
        child.parent = None

    def notify_update_progress_children_fields_are_updated(self) -> None:
        for child in self:
            child.notify_update_progress_current_field_is_updated()
            child.notify_update_progress_children_fields_are_updated()

    def dd(self) -> None:
        for context in self:
            context.dd()

    class ChildContextEnumerator:
        __parent: "FieldUpdateContextContainer"
        __current_child: "FieldUpdateContext"

        def __init__(self, parent: "FieldUpdateContextContainer") -> None:
            self.__parent = parent
            self.__current_child = None

        @property
        def current(self) -> "object | FieldUpdateContext":
            if self.__current_child is None:
                raise InvalidOperationException()

            return self.__current_child

        def dispose(self) -> None:
            # Nothing to dispose.
            pass

        def move_next(self) -> bool:
            if self.__current_child is None:
                self.__current_child = self.__parent.first_child
            else:
                self.__current_child = self.__current_child.next_sibling

            return self.__current_child is not None

        def reset(self) -> None:
            self.__current_child = None

        def __iter__(self):
            return self

        def __next__(self) -> "FieldUpdateContext":
            if self.move_next():
                return self.current

            raise StopIteration

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            self.dispose()
