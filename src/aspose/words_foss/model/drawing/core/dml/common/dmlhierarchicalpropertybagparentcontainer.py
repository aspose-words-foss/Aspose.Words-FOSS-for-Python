from __future__ import annotations
import copy
from typing import overload

from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybagparentprovider import IDmlHierarchicalPropertyBagParentProvider
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybag import IDmlHierarchicalPropertyBag


class DmlHierarchicalPropertyBagParentContainer(IDmlHierarchicalPropertyBagParentProvider):
    @overload
    def __init__(self, parentBag: IDmlHierarchicalPropertyBag, /) -> None: ...
    @overload
    def __init__(self) -> None: ...
    def __init__(self, parentBag: IDmlHierarchicalPropertyBag = ..., /) -> None:
        self.__parent_bag: IDmlHierarchicalPropertyBag = None
        if parentBag is not ...:
            self.__parent_bag = parentBag

    def clone(self) -> IDmlHierarchicalPropertyBagParentProvider:
        lhs = copy.copy(self)
        if self.__parent_bag is not None:
            lhs.__parent_bag = self.__parent_bag.clone()
        return lhs

    @property
    def parent_bag(self) -> IDmlHierarchicalPropertyBag:
        return self.__parent_bag

    @parent_bag.setter
    def parent_bag(self, value: IDmlHierarchicalPropertyBag) -> None:
        self.__parent_bag = value