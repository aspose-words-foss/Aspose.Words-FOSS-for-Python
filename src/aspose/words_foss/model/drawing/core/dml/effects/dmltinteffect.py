from __future__ import annotations
import math

from aspose.words_foss.model.drawing.core.dml.effects.dmleffect import DmlEffect
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.core.dml.effects.dmleffecttype import DmlEffectType
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DmlEffectType = _lazy_import(globals(), 'DmlEffectType', 'aspose.words_foss.model.drawing.core.dml.effects.dmleffecttype', 'DmlEffectType')


class DmlTintEffect(DmlEffect):
    def __init__(self) -> None:
        super().__init__()
        self.__amount: float = 0.0
        self.__hue: float = 0.0

    @property
    def amount(self) -> float:
        return self.__amount

    @amount.setter
    def amount(self, value: float) -> None:
        self.__amount = value

    @property
    def hue(self) -> float:
        return self.__hue

    @hue.setter
    def hue(self, value: float) -> None:
        self.__hue = value

    @property
    def type_(self) -> DmlEffectType:
        return DmlEffectType.Tint

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False
        value = obj
        hue_equal = value.hue == self.hue or (math.isnan(value.hue) and math.isnan(self.hue))
        return hue_equal and mathutil.are_equal(value.amount, self.amount)

    def get_hash_code(self) -> int:
        h = super().get_hash_code()
        h ^= hash(self.amount)
        h ^= hash(self.hue)
        return h

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()