from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.effects.dmleffect import DmlEffect
from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.core.dml.effects.dmleffecttype import DmlEffectType
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DmlEffectType = _lazy_import(globals(), 'DmlEffectType', 'aspose.words_foss.model.drawing.core.dml.effects.dmleffecttype', 'DmlEffectType')


class DmlHueSaturationLuminanceEffect(DmlEffect):
    def __init__(self) -> None:
        super().__init__()
        self.__hue: DmlAngle = DmlAngle()
        self.__luminance: float = 0.0
        self.__saturation: float = 0.0

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False

        value = obj
        return (
            value.hue == self.hue
            and mathutil.are_equal(value.luminance, self.luminance)
            and mathutil.are_equal(value.saturation, self.saturation)
        )

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        h = super().get_hash_code()
        h ^= self.hue.get_hash_code()
        h ^= hash(self.luminance)
        h ^= hash(self.saturation)
        return h

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def hue(self) -> DmlAngle:
        return self.__hue

    @hue.setter
    def hue(self, value: DmlAngle) -> None:
        self.__hue = value

    @property
    def luminance(self) -> float:
        return self.__luminance

    @luminance.setter
    def luminance(self, value: float) -> None:
        self.__luminance = value

    @property
    def saturation(self) -> float:
        return self.__saturation

    @saturation.setter
    def saturation(self, value: float) -> None:
        self.__saturation = value

    @property
    def type_(self) -> DmlEffectType:
        return DmlEffectType.HueSaturationLuminance