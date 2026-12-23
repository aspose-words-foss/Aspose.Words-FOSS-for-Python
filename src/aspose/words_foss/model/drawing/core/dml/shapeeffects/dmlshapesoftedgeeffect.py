from __future__ import annotations
import copy
from typing import cast

from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffect import DmlShapeEffect
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype import DmlShapeEffectType
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DmlShapeEffectType = _lazy_import(globals(), 'DmlShapeEffectType', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype', 'DmlShapeEffectType')


class DmlShapeSoftEdgeEffect(DmlShapeEffect):
    def __init__(self) -> None:
        super().__init__()
        self.__radius: float = 0.0

    def clone(self) -> DmlShapeEffect:
        return copy.copy(self)

    @property
    def effect_type(self) -> DmlShapeEffectType:
        return DmlShapeEffectType.SoftEdges

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False
        value = cast("DmlShapeSoftEdgeEffect", obj)
        return mathutil.are_equal(value.radius, self.radius)

    def get_hash_code(self) -> int:
        result = super().get_hash_code()
        result ^= hash(self.radius)
        return result

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def radius(self) -> float:
        return self.__radius

    @radius.setter
    def radius(self, value: float) -> None:
        self.__radius = value