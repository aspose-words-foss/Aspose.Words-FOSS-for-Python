from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.effects.dmleffect import DmlEffect
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.core.dml.effects.dmleffecttype import DmlEffectType
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DmlEffectType = _lazy_import(globals(), 'DmlEffectType', 'aspose.words_foss.model.drawing.core.dml.effects.dmleffecttype', 'DmlEffectType')


class DmlBiLevelEffect(DmlEffect):
    def __init__(self) -> None:
        super().__init__()
        self.__threshold: float = 0.0

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False

        value: DmlBiLevelEffect = obj

        return mathutil.are_equal(value.threshold, self.threshold)

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        hash_code = super().get_hash_code()
        hash_code ^= hash(self.threshold)
        return hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def threshold(self) -> float:
        return self.__threshold

    @threshold.setter
    def threshold(self, value: float) -> None:
        self.__threshold = value

    @property
    def type_(self) -> DmlEffectType:
        return DmlEffectType.BiLevel