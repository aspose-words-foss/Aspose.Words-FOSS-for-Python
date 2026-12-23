from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.effects.dmleffect import DmlEffect
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.core.dml.effects.dmleffecttype import DmlEffectType
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DmlEffectType = _lazy_import(globals(), 'DmlEffectType', 'aspose.words_foss.model.drawing.core.dml.effects.dmleffecttype', 'DmlEffectType')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class DmlLuminanceEffect(DmlEffect):
    def __init__(self) -> None:
        super().__init__()
        self.__brightness: float = 0.0
        self.__contrast: float = 0.0

    @property
    def brightness(self) -> float:
        return self.__brightness

    @brightness.setter
    def brightness(self, value: float) -> None:
        if (value < 0.0) or (value > 1.0):
            raise ArgumentOutOfRangeException("value")

        self.__brightness = value

    @property
    def contrast(self) -> float:
        return self.__contrast

    @contrast.setter
    def contrast(self, value: float) -> None:
        if (value < 0.0) or (value > 1.0):
            raise ArgumentOutOfRangeException("value")

        self.__contrast = value

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False

        value: DmlLuminanceEffect = obj

        return mathutil.are_equal(value.brightness, self.brightness) and mathutil.are_equal(
            value.contrast, self.contrast
        )

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        hash_code = super().get_hash_code()
        hash_code ^= hash(self.brightness)
        hash_code ^= hash(self.contrast)
        return hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def type_(self) -> DmlEffectType:
        return DmlEffectType.Luminance