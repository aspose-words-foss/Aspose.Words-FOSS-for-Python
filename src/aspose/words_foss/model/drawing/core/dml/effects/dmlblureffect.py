from __future__ import annotations
import struct

from aspose.words_foss.model.drawing.core.dml.effects.dmleffect import DmlEffect
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml.effects.dmleffecttype import DmlEffectType
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    DmlEffectType = _lazy_import(globals(), 'DmlEffectType', 'aspose.words_foss.model.drawing.core.dml.effects.dmleffecttype', 'DmlEffectType')


def _to_int32(value: int) -> int:
    value &= 0xFFFFFFFF
    if value & 0x80000000:
        return value - 0x100000000
    return value


def _double_get_hash_code(value: float) -> int:
    bits = struct.unpack("<q", struct.pack("<d", value))[0]
    if ((bits - 1) & 0x7FFFFFFFFFFFFFFF) >= 0x7FF0000000000000:
        bits &= 0x7FF0000000000000
    return _to_int32(bits) ^ _to_int32(bits >> 32)


class DmlBlurEffect(DmlEffect):
    def __init__(self) -> None:
        super().__init__()
        self.__crop_to_original_size: bool = True
        self.__grow: bool = True
        self.__radius: float = 0.0
        self.__background_color: DrColor = DrColor(1, 255, 255, 255)

    @property
    def background_color(self) -> DrColor:
        return self.__background_color

    @background_color.setter
    def background_color(self, value: DrColor) -> None:
        self.__background_color = value

    @property
    def crop_to_original_size(self) -> bool:
        return self.__crop_to_original_size

    @crop_to_original_size.setter
    def crop_to_original_size(self, value: bool) -> None:
        self.__crop_to_original_size = value

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False

        value = obj
        return (value.grow == self.grow) and mathutil.are_equal(value.radius, self.radius)

    def get_hash_code(self) -> int:
        hash_code = _to_int32(super().get_hash_code())
        hash_code ^= _double_get_hash_code(self.radius)
        hash_code ^= int(self.grow)
        return _to_int32(hash_code)

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def grow(self) -> bool:
        return self.__grow

    @grow.setter
    def grow(self, value: bool) -> None:
        self.__grow = value

    @property
    def radius(self) -> float:
        return self.__radius

    @radius.setter
    def radius(self, value: float) -> None:
        self.__radius = value

    @property
    def type_(self) -> DmlEffectType:
        return DmlEffectType.Blur