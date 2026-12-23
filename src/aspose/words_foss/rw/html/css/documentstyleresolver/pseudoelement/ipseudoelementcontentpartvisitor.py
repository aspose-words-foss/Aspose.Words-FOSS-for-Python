from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle


class IPseudoElementContentPartVisitor(ABC):
    @abstractmethod
    def visit_attr(self, attributeName: str) -> None:
        raise NotImplementedError

    @abstractmethod
    def visit_counter(self, counterName: str, counterStyle: NumberStyle) -> None:
        raise NotImplementedError

    @abstractmethod
    def visit_counters(self, counterName: str, separator: str, counterStyle: NumberStyle) -> None:
        raise NotImplementedError

    @abstractmethod
    def visit_text(self, text: str) -> None:
        raise NotImplementedError