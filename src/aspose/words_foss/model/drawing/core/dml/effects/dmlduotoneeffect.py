from __future__ import annotations
import copy

from aspose.words_foss.model.drawing.core.dml.effects.dmleffect import DmlEffect
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.effects.dmleffecttype import DmlEffectType
else:
    DmlEffectType = _lazy_import(globals(), 'DmlEffectType', 'aspose.words_foss.model.drawing.core.dml.effects.dmleffecttype', 'DmlEffectType')


def _object_equals(a: object, b: object) -> bool:
    if a is b:
        return True
    if a is None or b is None:
        return False
    return a == b


class DmlDuotoneEffect(DmlEffect):
    def __init__(self) -> None:
        super().__init__()
        self.__color_1: DmlColor = None
        self.__color_2: DmlColor = None

    def clone(self) -> DmlEffect:
        lhs = copy.copy(self)
        if self.__color_1 is not None:
            lhs.__color_1 = self.__color_1.clone()
        if self.__color_2 is not None:
            lhs.__color_2 = self.__color_2.clone()
        return lhs

    @property
    def color_1(self) -> DmlColor:
        return self.__color_1

    @color_1.setter
    def color_1(self, value: DmlColor) -> None:
        self.__color_1 = value

    @property
    def color_2(self) -> DmlColor:
        return self.__color_2

    @color_2.setter
    def color_2(self, value: DmlColor) -> None:
        self.__color_2 = value

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False
        value = obj
        return (
            _object_equals(value.color_1, self.color_1)
            and _object_equals(value.color_2, self.color_2)
        )

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        hash_code = super().get_hash_code()
        if self.color_1 is not None:
            hash_code ^= self.color_1.get_hash_code()
        if self.color_2 is not None:
            hash_code ^= self.color_2.get_hash_code()
        return hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def type_(self) -> DmlEffectType:
        return DmlEffectType.Duotone