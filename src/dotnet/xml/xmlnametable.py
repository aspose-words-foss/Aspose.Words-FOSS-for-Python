from __future__ import annotations

from abc import ABC, abstractmethod


class XmlNameTable(ABC):

    @abstractmethod
    def add(self, array: str) -> str:
        raise NotImplementedError

    @abstractmethod
    def get(self, array: str) -> str | None:
        raise NotImplementedError
