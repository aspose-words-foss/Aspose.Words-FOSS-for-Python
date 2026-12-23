from __future__ import annotations

from abc import ABC, abstractmethod


class IComplexAttr(ABC):

    @abstractmethod
    def deep_clone_complex_attr(self) -> IComplexAttr:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_inherited_complex_attr(self) -> bool:
        raise NotImplementedError