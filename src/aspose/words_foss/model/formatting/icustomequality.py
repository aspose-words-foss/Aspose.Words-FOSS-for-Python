from __future__ import annotations

from abc import ABC, abstractmethod


class ICustomEquality(ABC):
    @abstractmethod
    def has_same_value(self, attr: ICustomEquality) -> bool:
        raise NotImplementedError