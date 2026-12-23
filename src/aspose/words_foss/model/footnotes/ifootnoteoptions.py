from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.footnotes.footnotelocation import FootnoteLocation
    from aspose.words_foss.model.footnotes.footnotenumberingrule import FootnoteNumberingRule
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle


class IFootnoteOptions(ABC):

    @property
    @abstractmethod
    def location(self) -> FootnoteLocation:
        raise NotImplementedError

    @location.setter
    @abstractmethod
    def location(self, value: FootnoteLocation) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def number_style(self) -> NumberStyle:
        raise NotImplementedError

    @number_style.setter
    @abstractmethod
    def number_style(self, value: NumberStyle) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def restart_rule(self) -> FootnoteNumberingRule:
        raise NotImplementedError

    @restart_rule.setter
    @abstractmethod
    def restart_rule(self, value: FootnoteNumberingRule) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def start_number(self) -> int:
        raise NotImplementedError

    @start_number.setter
    @abstractmethod
    def start_number(self, value: int) -> None:
        raise NotImplementedError