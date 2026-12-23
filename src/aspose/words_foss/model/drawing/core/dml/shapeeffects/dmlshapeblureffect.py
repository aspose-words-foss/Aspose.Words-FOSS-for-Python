from __future__ import annotations
import copy

from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffect import DmlShapeEffect
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml.effects.dmlblureffect import DmlBlurEffect
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype import DmlShapeEffectType
else:
    DmlBlurEffect = _lazy_import(globals(), 'DmlBlurEffect', 'aspose.words_foss.model.drawing.core.dml.effects.dmlblureffect', 'DmlBlurEffect')
    DmlShapeEffectType = _lazy_import(globals(), 'DmlShapeEffectType', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype', 'DmlShapeEffectType')


class DmlShapeBlurEffect(DmlShapeEffect):
    def __init__(self) -> None:
        super().__init__()
        self.__blur: DmlBlurEffect = DmlBlurEffect()
        self.__blur.crop_to_original_size = False

    @property
    def background_color(self) -> DrColor:
        return self.__blur.background_color

    @background_color.setter
    def background_color(self, value: DrColor) -> None:
        self.__blur.background_color = value

    @property
    def blur(self) -> DmlBlurEffect:
        return self.__blur

    def clone(self) -> DmlShapeEffect:
        lhs: DmlShapeBlurEffect = copy.copy(self)
        if self.__blur is not None:
            lhs.__blur = self.__blur.clone()
        return lhs

    @property
    def effect_type(self) -> DmlShapeEffectType:
        return DmlShapeEffectType.Blur

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False
        value: DmlShapeBlurEffect = obj
        first = value.blur
        second = self.blur
        if first is second:
            return True
        if first is None or second is None:
            return False
        return first == second

    def get_hash_code(self) -> int:
        hash_code = super().get_hash_code()
        hash_code ^= self.blur.get_hash_code()
        return hash_code

    @property
    def grow(self) -> bool:
        return self.__blur.grow

    @grow.setter
    def grow(self, value: bool) -> None:
        self.__blur.grow = value

    @property
    def radius(self) -> float:
        return self.__blur.radius

    @radius.setter
    def radius(self, value: float) -> None:
        self.__blur.radius = value

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()