from __future__ import annotations
from abc import ABC, abstractmethod
from typing import overload

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.document.revisionsview import RevisionsView


class ISectionAttrSource(ABC):
    @abstractmethod
    def clear_section_attrs(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def fetch_inherited_section_attr(self, key: int) -> object:
        raise NotImplementedError

    @overload
    def fetch_section_attr(self, key: int, /) -> object: ...

    @overload
    def fetch_section_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...

    @abstractmethod
    def fetch_section_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        raise NotImplementedError

    @overload
    def get_direct_section_attr(self, key: int, /) -> object: ...

    @overload
    def get_direct_section_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...

    @abstractmethod
    def get_direct_section_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        raise NotImplementedError

    @overload
    def set_section_attr(self, key: int, value: object, /) -> None: ...

    @overload
    def set_section_attr(self, key: int, value: object, revisionsView: RevisionsView, /) -> None: ...

    @abstractmethod
    def set_section_attr(self, key: int, value: object, revisionsView: RevisionsView = ..., /) -> None:
        raise NotImplementedError