from __future__ import annotations
import copy
import struct

from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffect import DmlShapeEffect
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype import DmlShapeEffectType
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DmlShapeEffectType = _lazy_import(globals(), 'DmlShapeEffectType', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype', 'DmlShapeEffectType')


def _object_equals(left: object, right: object) -> bool:
    if left is right:
        return True
    if left is None or right is None:
        return False
    return left == right


def _double_hash_code(value: float) -> int:
    bits = struct.unpack("<Q", struct.pack("<d", value))[0]
    magnitude = bits & 0x7FFFFFFFFFFFFFFF
    if ((magnitude - 1) & 0xFFFFFFFFFFFFFFFF) >= 0x7FEFFFFFFFFFFFFF:
        bits &= 0x7FF0000000000000
    folded = (bits & 0xFFFFFFFF) ^ ((bits >> 32) & 0xFFFFFFFF)
    if folded >= 0x80000000:
        folded -= 0x100000000
    return folded


class DmlShapeGlowEffect(DmlShapeEffect):
    def __init__(self) -> None:
        super().__init__()
        self.__color: DmlColor | None = None
        self.__raduis: float = 0.0

    def clone(self) -> DmlShapeEffect:
        lhs = copy.copy(self)
        if self.__color is not None:
            lhs.__color = self.__color.clone()
        return lhs

    @property
    def color(self) -> DmlColor:
        return self.__color

    @color.setter
    def color(self, value: DmlColor) -> None:
        self.__color = value

    @property
    def effect_type(self) -> DmlShapeEffectType:
        return DmlShapeEffectType.Glow

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False
        value: DmlShapeGlowEffect = obj
        return _object_equals(value.color, self.color) and mathutil.are_equal(value.radius, self.radius)

    def get_hash_code(self) -> int:
        hash_value = super().get_hash_code()
        if self.color is not None:
            hash_value ^= self.color.get_hash_code()
        hash_value ^= _double_hash_code(self.radius)
        return hash_value

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def is_empty(self) -> bool:
        return mathutil.is_zero(self.__raduis)

    @property
    def radius(self) -> float:
        return self.__raduis

    @radius.setter
    def radius(self, value: float) -> None:
        self.__raduis = value