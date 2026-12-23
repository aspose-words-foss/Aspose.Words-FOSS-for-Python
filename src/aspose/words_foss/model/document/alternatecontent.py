import copy
from typing import TYPE_CHECKING

from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode


class AlternateContent(IComplexAttr):
    def __init__(self) -> None:
        self.__fall_back: "CompositeNode" = None
        self.__requires: str = None

    def deep_clone_complex_attr(self) -> IComplexAttr:
        altc = copy.copy(self)
        altc.__fall_back = self.__fall_back.clone(True) if self.__fall_back is not None else None
        return altc

    @property
    def fall_back(self) -> "CompositeNode":
        return self.__fall_back

    @fall_back.setter
    def fall_back(self, value: "CompositeNode") -> None:
        self.__fall_back = value

    def get_hash_code(self) -> int:
        # Nodes do not support GetHashCode now: take from type.
        hash_code = hash(type(self.__fall_back)) if self.__fall_back is not None else 0
        hash_code = (hash_code * 397) ^ (hash(self.__requires) if self.__requires is not None else 0)
        hash_code &= 0xFFFFFFFF
        if hash_code >= 0x80000000:
            hash_code -= 0x100000000
        return hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def is_inherited_complex_attr(self) -> bool:
        return False

    @property
    def requires(self) -> str:
        return self.__requires

    @requires.setter
    def requires(self, value: str) -> None:
        self.__requires = value