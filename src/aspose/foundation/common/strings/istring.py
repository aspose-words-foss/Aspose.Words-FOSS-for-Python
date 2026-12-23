from __future__ import annotations

from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.common.strings.ichar import IChar


class IString(ABC):
    @abstractmethod
    def index_of(self, value: str) -> int:
        raise NotImplementedError

    @property
    @abstractmethod
    def length(self) -> int:
        raise NotImplementedError

    @abstractmethod
    def remove(self, startIndex: int, count: int) -> IString:
        raise NotImplementedError

    @abstractmethod
    def replace(self, oldValue: str, newValue: str) -> IString:
        raise NotImplementedError

    @abstractmethod
    def to_lower(self) -> IString:
        raise NotImplementedError

    @abstractmethod
    def to_system_string(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def to_upper(self) -> IString:
        raise NotImplementedError

    @abstractmethod
    def __getitem__(self, index: int) -> IChar:
        raise NotImplementedError