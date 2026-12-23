from __future__ import annotations
from abc import ABC, abstractmethod
from typing import overload

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.document.revisionsview import RevisionsView


class IParaAttrSource(ABC):
    @abstractmethod
    def clear_para_attrs(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def fetch_inherited_para_attr(self, key: int) -> object:
        raise NotImplementedError

    @abstractmethod
    def fetch_para_attr(self, key: int) -> object:
        raise NotImplementedError

    @overload
    def get_direct_para_attr(self, key: int, /) -> object: ...

    @overload
    def get_direct_para_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...

    @abstractmethod
    def get_direct_para_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        raise NotImplementedError

    @abstractmethod
    def remove_para_attr(self, key: int) -> None:
        raise NotImplementedError

    @abstractmethod
    def set_para_attr(self, key: int, value: object) -> None:
        raise NotImplementedError