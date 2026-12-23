from __future__ import annotations

from abc import ABC, abstractmethod


class DmlTextSpacing(ABC):
    @abstractmethod
    def clone(self) -> DmlTextSpacing:
        raise NotImplementedError