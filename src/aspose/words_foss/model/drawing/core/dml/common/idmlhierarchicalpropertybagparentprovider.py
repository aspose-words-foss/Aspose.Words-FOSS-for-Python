from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybag import IDmlHierarchicalPropertyBag


class IDmlHierarchicalPropertyBagParentProvider(ABC):
    @abstractmethod
    def clone(self) -> "IDmlHierarchicalPropertyBagParentProvider":
        raise NotImplementedError

    @property
    @abstractmethod
    def parent_bag(self) -> IDmlHierarchicalPropertyBag:
        raise NotImplementedError
