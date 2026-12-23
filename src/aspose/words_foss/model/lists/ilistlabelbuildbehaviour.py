from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle


class IListLabelBuildBehaviour(ABC):
    @abstractmethod
    def finalize_list_label_length(self, listLabelLength: int) -> int:
        raise NotImplementedError

    @abstractmethod
    def normalize_number_style(self, numberStyle: NumberStyle) -> NumberStyle:
        raise NotImplementedError

    @abstractmethod
    def notify_list_number_appended(self, listLabelLength: int) -> None:
        raise NotImplementedError

    @abstractmethod
    def should_append_not_list_number_char(self, c: str) -> bool:
        raise NotImplementedError