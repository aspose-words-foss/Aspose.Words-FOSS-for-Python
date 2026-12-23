from __future__ import annotations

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


class DmlColorChangeEffect(DmlEffect):
    def __init__(self) -> None:
        super().__init__()
        self.__source_color = None
        self.__destination_color = None
        self.__consider_alpha_values = False

    @property
    def consider_alpha_values(self) -> bool:
        return self.__consider_alpha_values

    @consider_alpha_values.setter
    def consider_alpha_values(self, value: bool) -> None:
        self.__consider_alpha_values = value

    @property
    def destination_color(self) -> DmlColor:
        return self.__destination_color

    @destination_color.setter
    def destination_color(self, value: DmlColor) -> None:
        self.__destination_color = value

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False
        value: DmlColorChangeEffect = obj
        return (
            value.consider_alpha_values == self.consider_alpha_values
            and _object_equals(value.source_color, self.source_color)
            and _object_equals(value.destination_color, self.destination_color)
        )

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        hash_value = super().get_hash_code()
        if self.source_color is not None:
            hash_value ^= self.source_color.get_hash_code()
        if self.destination_color is not None:
            hash_value ^= self.destination_color.get_hash_code()
        hash_value ^= int(self.consider_alpha_values)
        return hash_value

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def source_color(self) -> DmlColor:
        return self.__source_color

    @source_color.setter
    def source_color(self, value: DmlColor) -> None:
        self.__source_color = value

    @property
    def type_(self) -> DmlEffectType:
        return DmlEffectType.ColorChange