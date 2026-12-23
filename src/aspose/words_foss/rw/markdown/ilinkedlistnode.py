from __future__ import annotations

from abc import ABC, abstractmethod


class ILinkedListNode(ABC):
    @property
    @abstractmethod
    def index(self) -> int:
        raise NotImplementedError

    @index.setter
    @abstractmethod
    def index(self, value: int) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_not_included(self) -> bool:
        raise NotImplementedError

    @abstractmethod
    def mark_as_removed(self) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def next_node(self) -> ILinkedListNode:
        raise NotImplementedError

    @next_node.setter
    @abstractmethod
    def next_node(self, value: ILinkedListNode) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def prev_node(self) -> ILinkedListNode:
        raise NotImplementedError

    @prev_node.setter
    @abstractmethod
    def prev_node(self, value: ILinkedListNode) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def secondary_index(self) -> int:
        raise NotImplementedError

    @secondary_index.setter
    @abstractmethod
    def secondary_index(self, value: int) -> None:
        raise NotImplementedError