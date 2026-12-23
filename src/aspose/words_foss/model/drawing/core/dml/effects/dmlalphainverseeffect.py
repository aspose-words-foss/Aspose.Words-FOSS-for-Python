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


class DmlAlphaInverseEffect(DmlEffect):
    def __init__(self) -> None:
        super().__init__()
        self.__color: DmlColor = None

    def clone(self) -> DmlEffect:
        lhs: DmlAlphaInverseEffect = copy.copy(self)
        if self.__color is not None:
            lhs.__color = self.__color.clone()
        return lhs

    @property
    def color(self) -> DmlColor:
        return self.__color

    @color.setter
    def color(self, value: DmlColor) -> None:
        self.__color = value

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False
        value: DmlAlphaInverseEffect = obj
        return value.color == self.color

    def get_hash_code(self) -> int:
        hash_ = super().get_hash_code()
        hash_ ^= self.color.get_hash_code()
        return hash_

    @property
    def type_(self) -> DmlEffectType:
        return DmlEffectType.AlphaInverse

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()