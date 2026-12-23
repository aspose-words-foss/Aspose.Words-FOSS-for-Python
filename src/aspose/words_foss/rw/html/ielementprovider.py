from __future__ import annotations

from abc import ABC, abstractmethod
from typing import overload


class IElementProvider(ABC):
    @property
    @abstractmethod
    def element_name(self) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def element_namespace(self) -> str:
        raise NotImplementedError

    @overload
    def get_attribute_value(self, attribName: str, /) -> str: ...

    @overload
    def get_attribute_value(self, attribName: str, def_: str, /) -> str: ...

    @abstractmethod
    def get_attribute_value(self, attribName: str, def_: str = ..., /) -> str:
        raise NotImplementedError

    @abstractmethod
    def get_child_elements(self) -> list[IElementProvider]:
        raise NotImplementedError

    @abstractmethod
    def get_classes(self) -> list[str]:
        raise NotImplementedError

    @abstractmethod
    def get_first_child_element(self) -> IElementProvider:
        raise NotImplementedError

    @abstractmethod
    def get_inner_text(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def get_language(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def get_next_sibling_element(self) -> IElementProvider:
        raise NotImplementedError

    @abstractmethod
    def get_parent_element(self) -> IElementProvider:
        raise NotImplementedError

    @abstractmethod
    def get_previous_sibling_element(self) -> IElementProvider:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_implicit(self) -> bool:
        raise NotImplementedError