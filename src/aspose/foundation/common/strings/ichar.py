from __future__ import annotations

from abc import ABC, abstractmethod


class IChar(ABC):
    @abstractmethod
    def to_lower(self) -> IChar:
        raise NotImplementedError

    @abstractmethod
    def to_system_char(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def to_upper(self) -> IChar:
        raise NotImplementedError