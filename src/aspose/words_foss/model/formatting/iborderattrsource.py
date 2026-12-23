from __future__ import annotations

from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.borders.bordertype import BorderType
    from dotnet.collections import SortedList


class IBorderAttrSource(ABC):
    @abstractmethod
    def fetch_inherited_border_attr(self, key: int) -> object:
        raise NotImplementedError

    @abstractmethod
    def get_direct_border_attr(self, key: int) -> object:
        raise NotImplementedError

    @property
    @abstractmethod
    def possible_border_keys(self) -> SortedList[BorderType, int]:
        raise NotImplementedError

    @abstractmethod
    def set_border_attr(self, key: int, value: object) -> None:
        raise NotImplementedError