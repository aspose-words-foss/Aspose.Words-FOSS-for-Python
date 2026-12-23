from __future__ import annotations
import copy

from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlalpha import DmlAlpha
from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffect import DmlShapeEffect
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.colors.dmlpercentagergbcolor import DmlPercentageRgbColor
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype import DmlShapeEffectType
    from aspose.words_foss.model.drawing.shadowtype import ShadowType
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DmlPercentageRgbColor = _lazy_import(globals(), 'DmlPercentageRgbColor', 'aspose.words_foss.model.drawing.core.dml.colors.dmlpercentagergbcolor', 'DmlPercentageRgbColor')
    DmlShapeEffectType = _lazy_import(globals(), 'DmlShapeEffectType', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype', 'DmlShapeEffectType')
    ShadowType = _lazy_import(globals(), 'ShadowType', 'aspose.words_foss.model.drawing.shadowtype', 'ShadowType')


class DmlShapeInnerShadowEffect(DmlShapeEffect):
    def __init__(self) -> None:
        super().__init__()
        self.__color: DmlColor = DmlPercentageRgbColor()
        self.__blur_radius: float = 0.0
        self.__direction: DmlAngle = DmlAngle(0)
        self.__distance: float = 0.0
        self.__color.alpha = DmlAlpha()
        self.__color.alpha.value = 0.5

    @property
    def blur_radius(self) -> float:
        return self.__blur_radius

    @blur_radius.setter
    def blur_radius(self, value: float) -> None:
        self.__blur_radius = value

    def clone(self) -> DmlShapeEffect:
        lhs: DmlShapeInnerShadowEffect = copy.copy(self)
        if self.__color is not None:
            lhs.__color = self.__color.clone()
        # The DmlAngle field is skipped since the class is immutable.
        return lhs

    @property
    def color(self) -> DmlColor:
        return self.__color

    @color.setter
    def color(self, value: DmlColor) -> None:
        self.__color = value

    @property
    def direction(self) -> DmlAngle:
        return self.__direction

    @direction.setter
    def direction(self, value: DmlAngle) -> None:
        self.__direction = value

    @property
    def distance(self) -> float:
        return self.__distance

    @distance.setter
    def distance(self, value: float) -> None:
        self.__distance = value

    @property
    def effect_type(self) -> DmlShapeEffectType:
        return DmlShapeEffectType.InnerShadow

    def equals(self, obj: object) -> bool:
        if not super().equals(obj):
            return False

        value = obj

        return (
            value.color == self.color
            and value.direction == self.direction
            and mathutil.are_equal(value.blur_radius, self.blur_radius)
            and mathutil.are_equal(value.distance, self.distance)
        )

    def get_hash_code(self) -> int:
        hash_ = super().get_hash_code()
        if self.color is not None:
            hash_ ^= self.color.get_hash_code()
        hash_ ^= hash(self.blur_radius)
        hash_ ^= hash(self.direction.value)
        hash_ ^= hash(self.distance)
        return hash_

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def is_shadow_effect(self) -> bool:
        return True

    @property
    def shadow_type(self) -> ShadowType:
        if self.blur_radius == 63500 and self.distance == 50800 and self.direction.value == 13500000:
            return ShadowType.Shadow30

        if self.blur_radius == 63500 and self.distance == 50800 and self.direction.value == 16200000:
            return ShadowType.Shadow31

        if self.blur_radius == 63500 and self.distance == 50800 and self.direction.value == 18900000:
            return ShadowType.Shadow32

        if self.blur_radius == 63500 and self.distance == 50800 and self.direction.value == 10800000:
            return ShadowType.Shadow33

        if self.blur_radius == 114300 and self.distance == 0 and self.direction.value == 0:
            return ShadowType.Shadow34

        if self.blur_radius == 63500 and self.distance == 50800 and self.direction.value == 0:
            return ShadowType.Shadow35

        if self.blur_radius == 63500 and self.distance == 50800 and self.direction.value == 8100000:
            return ShadowType.Shadow36

        if self.blur_radius == 63500 and self.distance == 50800 and self.direction.value == 5400000:
            return ShadowType.Shadow37

        if self.blur_radius == 63500 and self.distance == 50800 and self.direction.value == 2700000:
            return ShadowType.Shadow38

        return ShadowType.ShadowMixed

    @shadow_type.setter
    def shadow_type(self, value: ShadowType) -> None:
        self.try_set_shadow_type(value)

    def try_set_shadow_type(self, shadowType: ShadowType) -> bool:
        if shadowType == ShadowType.Shadow30:
            self.blur_radius = 63500
            self.distance = 50800
            self.direction = DmlAngle(13500000)
        elif shadowType == ShadowType.Shadow31:
            self.blur_radius = 63500
            self.distance = 50800
            self.direction = DmlAngle(16200000)
        elif shadowType == ShadowType.Shadow32:
            self.blur_radius = 63500
            self.distance = 50800
            self.direction = DmlAngle(18900000)
        elif shadowType == ShadowType.Shadow33:
            self.blur_radius = 63500
            self.distance = 50800
            self.direction = DmlAngle(10800000)
        elif shadowType == ShadowType.Shadow34:
            self.blur_radius = 114300
            self.color.alpha = None
        elif shadowType == ShadowType.Shadow35:
            self.blur_radius = 63500
            self.distance = 50800
        elif shadowType == ShadowType.Shadow36:
            self.blur_radius = 63500
            self.distance = 50800
            self.direction = DmlAngle(8100000)
        elif shadowType == ShadowType.Shadow37:
            self.blur_radius = 63500
            self.distance = 50800
            self.direction = DmlAngle(5400000)
        elif shadowType == ShadowType.Shadow38:
            self.blur_radius = 63500
            self.distance = 50800
            self.direction = DmlAngle(2700000)
        else:
            return False

        return True