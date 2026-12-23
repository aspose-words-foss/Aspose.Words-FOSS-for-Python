from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

T = TypeVar("T")


class IComparer(ABC, Generic[T]):

    @abstractmethod
    def compare(self, x: T, y: T) -> int:
        raise NotImplementedError
